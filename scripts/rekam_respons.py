"""Merekam respons API .NET (data fiktif) sebagai acuan migrasi. Hanya untuk database sekali pakai."""
import base64, hashlib, json, os, subprocess, urllib.error, urllib.request, uuid

BASE = "http://localhost:5000"
OUT = "docs/contoh-respons"
EMAIL, PASSWORD = "contoh@aumo.test", "Contoh#12345"
token, urutan = None, 0


def psql(sql):
    return subprocess.check_output(["psql", os.environ["PG_URL"], "-AtF|", "-v", "ON_ERROR_STOP=1", "-c", sql], text=True).strip()


def buat_pengguna():
    salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac("sha512", PASSWORD.encode(), salt, 100_000, 32)
    head = b"\x01" + b"".join(n.to_bytes(4, "big") for n in (2, 100_000, 16))
    nilai = {"Id": str(uuid.uuid4()), "UserName": EMAIL, "NormalizedUserName": EMAIL.upper(), "Email": EMAIL,
             "NormalizedEmail": EMAIL.upper(), "EmailConfirmed": "true", "SecurityStamp": str(uuid.uuid4()),
             "PasswordHash": base64.b64encode(head + salt + key).decode()}
    bawaan = {"boolean": "false", "integer": "0", "uuid": str(uuid.uuid4()), "text": "Contoh",
              "character varying": "Contoh", "timestamp with time zone": "2026-01-01T00:00:00Z"}
    kolom = psql("select column_name, data_type from information_schema.columns where table_name='AspNetUsers' "
                 "and is_nullable='NO' and column_default is null")
    for baris in kolom.splitlines():
        nama, tipe = baris.split("|")
        nilai.setdefault(nama, bawaan[tipe])
    psql('insert into "AspNetUsers" (%s) values (%s)' % (
        ",".join(f'"{k}"' for k in nilai), ",".join(f"'{v}'" for v in nilai.values())))


def rekam(nama, metode, rute, body=None, auth=True):
    global urutan
    urutan += 1
    req = urllib.request.Request(BASE + rute, method=metode, data=None if body is None else json.dumps(body).encode())
    req.add_header("Content-Type", "application/json")
    if auth and token:
        req.add_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            status, raw = r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        status, raw = e.code, e.read().decode()
    try:
        isi = json.loads(raw) if raw else None
    except ValueError:
        isi = raw
    simpan = dict(isi, token="<disamarkan>") if isinstance(isi, dict) and "token" in isi else isi
    with open(f"{OUT}/{urutan:02d}-{nama}.json", "w") as f:
        json.dump({"permintaan": {"metode": metode, "rute": rute, "body": body}, "status": status, "respons": simpan},
                  f, indent=2, ensure_ascii=False)
    print(status, metode, rute)
    return isi


def baris(akun, debit=0, kredit=0, urut=1):
    return {"accountId": akun, "debit": debit, "credit": kredit, "lineDescription": "Contoh baris", "lineOrder": urut}


def jurnal(jenis, debit, kredit, jumlah):
    return {"journalType": jenis, "entryDate": "2026-01-15T00:00:00Z", "createdAt": "2026-01-15T00:00:00Z",
            "lines": [baris(debit, debit=jumlah), baris(kredit, kredit=jumlah, urut=2)]}


os.makedirs(OUT, exist_ok=True)
buat_pengguna()
api = "/api/v1"
rekam("root", "GET", "/", auth=False)
rekam("health", "GET", api + "/health", auth=False)
rekam("tanpa-login", "GET", api + "/periods", auth=False)
rekam("login-salah", "POST", api + "/auth/login", {"email": EMAIL, "password": "salah-sekali"}, auth=False)
masuk = rekam("login", "POST", api + "/auth/login", {"email": EMAIL, "password": PASSWORD, "isMobileClient": True}, auth=False)
token = masuk["token"]
rekam("profil", "GET", api + "/auth/me")
rekam("periode-buat", "POST", api + "/periods", {
    "month": 1, "year": 2026, "setupMode": "CreateNew",
    "cashAccountCode": "101", "cashAccountName": "Kas", "cashBalance": 1000000,
    "bankAccountCode": "102", "bankAccountName": "Bank", "bankBalance": 500000,
    "retainedEarningsAccountCode": "301", "retainedEarningsAccountName": "Laba Ditahan"})
daftar = rekam("periode-daftar", "GET", api + "/periods")
rekam("periode-terbuka", "GET", api + "/periods/open-info")
periode = int(psql('select "Id" from "AccountingPeriods" limit 1') or 0)
rekam("periode-pilih", "POST", f"{api}/periods/select/{periode}")
for kode, nama, jenis in ((401, "Pendapatan Jasa", "OperatingIncome"), (501, "Beban Listrik", "OperatingExpenses")):
    rekam(f"akun-buat-{kode}", "POST", api + "/chart-of-accounts", {"referenceNumber": kode, "accountName": nama, "type": jenis})
rekam("akun-tidak-sah", "POST", api + "/chart-of-accounts", {"referenceNumber": 1, "accountName": "", "type": "Salah"})
rekam("akun-daftar", "GET", api + "/chart-of-accounts")
akun = {int(b.split("|")[0]): int(b.split("|")[1]) for b in psql('select "ReferenceNumber","Id" from "ChartOfAccounts"').splitlines()}
rekam("nomor-berikut", "GET", api + "/journal-entry/next-transaction-number?journalType=General&entryDate=2026-01-15")
j = rekam("jurnal-umum-buat", "POST", api + "/journal-entry/create", jurnal("General", akun[101], akun[401], 250000))
rekam("jurnal-tidak-seimbang", "POST", api + "/journal-entry/create",
      {**jurnal("General", akun[101], akun[401], 1000), "lines": [baris(akun[101], debit=1000), baris(akun[401], kredit=900, urut=2)]})
rekam("jurnal-detail", "GET", f"{api}/journal-entry/{j['entryId']}")
rekam("jurnal-tidak-ada", "GET", api + "/journal-entry/999999")
rekam("cari-keterangan", "GET", api + "/journal-entry/search-descriptions?q=Con")
a = rekam("jurnal-penyesuaian-buat", "POST", api + "/journal-entry/create", jurnal("Adjusting", akun[501], akun[101], 50000))
rekam("jurnal-koreksi-buat", "POST", f"{api}/journal-entry/{j['entryId']}/correcting-entry",
      {"entryDate": "2026-01-20T00:00:00Z", "reason": "Contoh koreksi", "lines": [baris(akun[401], debit=10000), baris(akun[101], kredit=10000, urut=2)]})
rekam("jurnal-pembalik-buat", "POST", api + "/reports/journals/reversing", {"adjustingEntryIds": [a["entryId"]]})


def laporan(tahap):
    for nama in ("journals/general", "journals/adjusting", "journals/correcting", "journals/reversing", "journals/closing",
                 "general-ledgers/permanent", "general-ledgers/temporary", "trial-balances?type=unadjusted",
                 "trial-balances?type=adjusted", "trial-balances?type=post-closing", "worksheet", "income-statement",
                 "retained-earnings", "statement-of-cash-flow", "statement-of-financial-position"):
        rekam(f"{tahap}-{nama.replace('/', '-').replace('?type=', '-')}", "GET", f"{api}/reports/{nama}")
    rekam(f"{tahap}-summary", "GET", api + "/summary")
    rekam(f"{tahap}-dashboard", "GET", api + "/dashboard?period=monthly")


laporan("terbuka")
rekam("periode-tutup", "POST", f"{api}/periods/close/{periode}")
laporan("tertutup")
rekam("notifikasi", "GET", api + "/notifications")

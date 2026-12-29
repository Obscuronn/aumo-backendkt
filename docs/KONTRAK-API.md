# Kontrak API Aumo (acuan migrasi)

Sumber: kode .NET pada commit `17f897d`.

## Ketentuan Umum

- Semua rute berawalan `/api/v1`. `/health` juga tersedia tanpa awalan; `/` berada di luar controller.
- "Login" berarti cookie Identity atau token Bearer.
- Nama properti JSON memakai camelCase.
- Galat validasi: 400 `{ success, message, errors[] }`.
- Galat umum: aturan domain 400, data tidak ada 404, bentrok data 409.
- Batas permintaan: `auth-strict` pada `/auth`. Kebijakan `global` (100 per menit per IP) hanya terpasang pada `/`; endpoint lain tidak dibatasi.
- Rute di luar controller: `/` , `/health` (health check), `/reference` (Scalar), dan OpenAPI.
- Perlu diuji: `/health` didaftarkan dua kali (health check dan `HealthController`). Pastikan respons yang benar-benar keluar sebelum ditiru.


## Autentikasi

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 1 | POST | `/api/v1/auth/login` | Publik | LoginRequest | success, message, userId, fullName, avatarUrl, token (bila requiresJwtToken); 401, 429 (lockoutEnd) |
| 2 | POST | `/api/v1/auth/google-login` | Publik | GoogleLoginRequest | sama dengan login; 401 |
| 3 | GET | `/api/v1/auth/google-login` | Publik | query redirectTo (bawaan /home) | redirect ke Google |
| 4 | GET | `/api/v1/auth/google-callback` | Publik | query redirectTo, remoteError | redirect; 400 |
| 5 | GET | `/api/v1/auth/me` | Login | - | success, data, id, userId, email, userName, fullName, phoneNumber, avatarUrl, bio, roles, customClaims |
| 6 | POST | `/api/v1/auth/logout` | Login | - | success, message |

## Bagan akun

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 7 | GET | `/api/v1/chart-of-accounts` | Login | GetAccountsQuery | hasil layanan akun |
| 8 | POST | `/api/v1/chart-of-accounts` | Login | CreateAccountRequestDto | hasil layanan, status dari result |
| 9 | PUT | `/api/v1/chart-of-accounts/{id}` | Login | UpdateAccountRequestDto | hasil layanan, status dari result |
| 10 | DELETE | `/api/v1/chart-of-accounts/{id}` | Login | - | hasil layanan, status dari result |

## Periode

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 11 | GET | `/api/v1/periods` | Login | - | daftar periode |
| 12 | GET | `/api/v1/periods/open-info` | Login | - | info periode terbuka |
| 13 | POST | `/api/v1/periods` | Login | CreatePeriodRequest | success, message, periodId; 400, 500 |
| 14 | POST | `/api/v1/periods/select/{id}` | Login | - | success, selectedPeriodId, message; 404 |
| 15 | POST | `/api/v1/periods/clear-selection` | Login | - | success, message |
| 16 | POST | `/api/v1/periods/close/{id}` | Login | - | hasil penutupan; 400, 404 |

## Jurnal

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 17 | GET | `/api/v1/journal-entry/{id}` | Login | - | success, entry; 404 |
| 18 | POST | `/api/v1/journal-entry/create` | Login | CreateJournalEntryRequest | success, message, entryId, transactionNumber |
| 19 | POST | `/api/v1/journal-entry/{id}/correcting-entry` | Login | CreateCorrectingEntryRequest | success, message, entryId, transactionNumber, sourceEntryId, journalType |
| 20 | GET | `/api/v1/journal-entry/search-descriptions` | Login | SearchDescriptionsQuery | array string (kosong bila q < 2 huruf) |
| 21 | GET | `/api/v1/journal-entry/next-transaction-number` | Login | NextTransactionNumberQuery | success, transactionNumber |

## Laporan jurnal

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 22 | GET | `/api/v1/reports/journals/general` | Login | - | lihat Lampiran B |
| 23 | GET | `/api/v1/reports/journals/adjusting` | Login | - | lihat Lampiran B |
| 24 | GET | `/api/v1/reports/journals/correcting` | Login | - | lihat Lampiran B |
| 25 | GET | `/api/v1/reports/journals/reversing` | Login | - | lihat Lampiran B |
| 26 | POST | `/api/v1/reports/journals/reversing` | Login | CreateReversingRequest | success, entries; 400 |
| 27 | GET | `/api/v1/reports/journals/closing` | Login | - | lihat Lampiran B |

## Buku besar

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 28 | GET | `/api/v1/reports/general-ledgers/permanent` | Login | - | success, hasPeriodSelected, selectedPeriodName, isTemporary, accounts; 404 |
| 29 | GET | `/api/v1/reports/general-ledgers/temporary` | Login | - | seperti permanent, ditambah netIncomeBeforeClosing; 404 |
| 30 | POST | `/api/v1/reports/general-ledgers/refresh` | Login | - | hasil refresh; 400 |

## Laporan

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 31 | GET | `/api/v1/reports/trial-balances` | Login | query type: unadjusted, adjusted, post-closing | lihat Lampiran B; 400 |
| 32 | GET | `/api/v1/reports/worksheet` | Login | - | lihat Lampiran B |
| 33 | GET | `/api/v1/reports/income-statement` | Login | - | lihat Lampiran B |
| 34 | GET | `/api/v1/reports/retained-earnings` | Login | - | lihat Lampiran B |
| 35 | GET | `/api/v1/reports/statement-of-cash-flow` | Login | - | lihat Lampiran B |
| 36 | GET | `/api/v1/reports/statement-of-financial-position` | Login | query isPostClosing | lihat Lampiran B |

## Ringkasan

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 37 | GET | `/api/v1/summary` | Login | - | success, data, totalJournal, activeCoa, activePeriodName, isPeriodOpen |
| 38 | GET | `/api/v1/dashboard` | Login | GetDashboardQuery | data dashboard |

## Pasar

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 39 | GET | `/api/v1/kurs` | Publik | GetKursQuery | success, data (base, target, rate, change), message |
| 40 | GET | `/api/v1/home/market-indicators` | Login | - | success, data, message |

## Notifikasi

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 41 | GET | `/api/v1/notifications` | Login | GetNotificationsQuery | daftar notifikasi |
| 42 | PUT | `/api/v1/notifications/{id}/read` | Login | - | 204; 404 |
| 43 | PUT | `/api/v1/notifications/read-all` | Login | - | 204 |

## Pengaturan

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 44 | PUT | `/api/v1/settings/profile` | Login | UpdateProfileRequest | hasil layanan |
| 45 | POST | `/api/v1/settings/avatar` | Login | form-data file atau avatar | success, message, avatarUrl |
| 46 | GET | `/api/v1/settings/avatars/{fileName}` | Publik | - | berkas gambar; 404 |
| 47 | POST | `/api/v1/settings/change-password` | Login | ChangePasswordRequest | hasil layanan |
| 48 | DELETE | `/api/v1/settings/delete-account` | Login | - | hasil layanan |
| 49 | POST | `/api/v1/settings/revoke-session/{sessionId}` | Login | - | hasil layanan |
| 50 | POST | `/api/v1/settings/revoke-all-sessions` | Login | - | hasil layanan |

## Sistem

| No | Metode | Rute | Akses | Masukan | Keluaran |
|---|---|---|---|---|---|
| 51 | GET | `/api/v1/health` | Publik | - | status, database, commit, timestamp; 503 |

## Lampiran A: Tipe Masukan

### LoginRequest

- `email`: `string`
- `password`: `string`
- `rememberMe`: `bool`
- `isDesktopClient`: `bool`
- `isMobileClient`: `bool`
- `userAgent`: `string?`
- `operatingSystem`: `string?`

### GoogleLoginRequest

- `idToken`: `string`
- `isDesktopClient`: `bool`
- `isMobileClient`: `bool`

### GetAccountsQuery

- `search`: `string?`
- `category`: `string?`

### CreateAccountRequestDto

- `referenceNumber`: `int`
- `accountName`: `string`
- `type`: `string`
- `role`: `string?`

### UpdateAccountRequestDto

- `referenceNumber`: `int`
- `accountName`: `string`
- `type`: `string`
- `role`: `string?`
- `isActive`: `bool`

### CreatePeriodRequest

- `month`: `int`
- `year`: `int`
- `setupMode`: `string`
- `cashAccountId`: `int?`
- `bankAccountId`: `int?`
- `retainedEarningsAccountId`: `int?`
- `cashAccountCode`: `string?`
- `cashAccountName`: `string?`
- `cashBalance`: `decimal?`
- `bankAccountCode`: `string?`
- `bankAccountName`: `string?`
- `bankBalance`: `decimal?`
- `retainedEarningsAccountCode`: `string?`
- `retainedEarningsAccountName`: `string?`

### CreateJournalEntryRequest

- `journalType`: `string`
- `entryDate`: `DateTime`
- `createdAt`: `DateTime`
- `lines`: `List<JournalEntryLineDto>`

### CreateCorrectingEntryRequest

- `entryDate`: `DateTime`
- `reason`: `string`
- `lines`: `List<JournalEntryLineDto>`

### SearchDescriptionsQuery

- `q`: `string?`

### NextTransactionNumberQuery

- `journalType`: `string?`
- `entryDate`: `DateTime?`

### CreateReversingRequest

- `adjustingEntryIds`: `List<int>`

### GetDashboardQuery

- `period`: `string?`

### GetKursQuery

- `baseCurrency`: `string?`
- `targetCurrency`: `string?`

### GetNotificationsQuery

- `limit`: `int`

### UpdateProfileRequest

- `fullName`: `string?`
- `userName`: `string?`
- `phoneNumber`: `string?`
- `bio`: `string?`
- `avatarUrl`: `string?`

### ChangePasswordRequest

- `currentPassword`: `string`
- `newPassword`: `string`

### JournalEntryLineDto

- `accountId`: `int`
- `lineDescription`: `string`
- `debit`: `decimal`
- `credit`: `decimal`
- `lineOrder`: `int`

## Lampiran B: Kode Respons Laporan

Disalin dari controller agar nama kolom persis.

### FinancialStatementsController.cs

```csharp
[HttpGet("income-statement")]
    public async Task<IActionResult> GetIncomeStatement()
    {
        var userId = User.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return Unauthorized(new { success = false, message = "User identity is invalid or expired." });
        }

        var period = await _statements.GetSelectedPeriodAsync(userId);
        if (period == null)
        {
            return Ok(new
            {
                success = true,
                hasPeriodSelected = false,
                message = NoPeriodMessage,
                selectedPeriodName = (string?)null,
                revenueAccounts = Array.Empty<object>(),
                expenseAccounts = Array.Empty<object>(),
                otherIncomeAccounts = Array.Empty<object>(),
                otherExpenseAccounts = Array.Empty<object>(),
            });
        }

        var statement = await _statements.BuildIncomeStatementAsync(userId, period);

        return Ok(new
        {
            success = true,
            hasPeriodSelected = true,
            selectedPeriodName = period.PeriodName,
            asOfDate = statement.AsOfDate,
            revenueAccounts = statement.Revenues,
            totalRevenue = statement.TotalRevenue,
            expenseAccounts = statement.OperatingExpenses,
            totalExpenses = statement.TotalOperatingExpenses,
            operatingIncome = statement.OperatingIncome,
            otherIncomeAccounts = statement.OtherIncome,
            otherExpenseAccounts = statement.OtherExpenses,
            totalOtherIncome = statement.TotalOtherIncome,
            totalOtherExpenses = statement.TotalOtherExpenses,
            netIncome = statement.NetIncome,
        });
    }

    // GET /api/v1/reports/retained-earnings
    [HttpGet("retained-earnings")]
    public async Task<IActionResult> GetRetainedEarnings()
    {
        var userId = User.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return Unauthorized(new { success = false, message = "User identity is invalid or expired." });
        }

        var period = await _statements.GetSelectedPeriodAsync(userId);
        if (period == null)
        {
            return Ok(new
            {
                success = true,
                hasPeriodSelected = false,
                message = NoPeriodMessage,
                selectedPeriodName = (string?)null,
                accountName = "Retained Earnings",
                startDate = (DateTime?)null,
                endDate = (DateTime?)null,
                beginningRetainedEarnings = 0m,
                netIncome = 0m,
                dividendsOrDraws = 0m,
                endingRetainedEarnings = 0m,
            });
        }

        var statement = await _statements.BuildRetainedEarningsAsync(userId, period);

        return Ok(new
        {
            success = true,
            hasPeriodSelected = true,
            selectedPeriodName = period.PeriodName,
            accountName = statement.AccountName,
            startDate = statement.StartDate,
            endDate = statement.EndDate,
            beginningRetainedEarnings = statement.BeginningBalance,
            netIncome = statement.NetIncome,
            dividendsOrDraws = statement.Dividends,
            endingRetainedEarnings = statement.EndingBalance,
        });
    }

    // GET /api/v1/reports/statement-of-cash-flow
    [HttpGet("statement-of-cash-flow")]
    public async Task<IActionResult> GetCashFlowStatement()
    {
        var userId = User.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return Unauthorized(new { success = false, message = "User identity is invalid or expired." });
        }

        var period = await _statements.GetSelectedPeriodAsync(userId);
        if (period == null)
        {
            return Ok(new
            {
                success = true,
                hasPeriodSelected = false,
                message = NoPeriodMessage,
                selectedPeriodName = (string?)null,
                operatingActivities = Array.Empty<object>(),
                netCashFromOperating = 0m,
                investingActivities = Array.Empty<object>(),
                netCashFromInvesting = 0m,
                financingActivities = Array.Empty<object>(),
                netCashFromFinancing = 0m,
                netChangeInCash = 0m,
                beginningCash = 0m,
                endingCash = 0m,
            });
        }

        var statement = await _statements.BuildCashFlowAsync(userId, period);

        return Ok(new
        {
            success = true,
            hasPeriodSelected = true,
            selectedPeriodName = period.PeriodName,
            operatingActivities = statement.OperatingActivities,
            netCashFromOperating = statement.NetCashFromOperating,
            investingActivities = statement.InvestingActivities,
            netCashFromInvesting = statement.NetCashFromInvesting,
            financingActivities = statement.FinancingActivities,
            netCashFromFinancing = statement.NetCashFromFinancing,
            netChangeInCash = statement.NetChangeInCash,
            beginningCash = statement.BeginningCash,
            endingCash = statement.EndingCash,
        });
    }

    // GET /api/v1/reports/statement-of-financial-position
    [HttpGet("statement-of-financial-position")]
    public async Task<IActionResult> GetStatementOfFinancialPosition([FromQuery] bool isPostClosing = false)
    {
        var userId = User.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return Unauthorized(new { success = false, message = "User identity is invalid or expired." });
        }

        var period = await _statements.GetSelectedPeriodAsync(userId);
        if (period == null)
        {
            return Ok(new
            {
                success = true,
                hasPeriodSelected = false,
                message = NoPeriodMessage,
                selectedPeriodName = (string?)null,
                assetAccounts = Array.Empty<object>(),
                totalAssets = 0m,
                liabilityAccounts = Array.Empty<object>(),
                totalLiabilities = 0m,
                equityAccounts = Array.Empty<object>(),
                totalEquity = 0m,
                totalLiabilitiesAndEquity = 0m,
                isBalanced = true,
            });
        }

        var sofp = await _statements.BuildSofpAsync(userId, period, isPostClosing);

        var equityAccounts = sofp.EquityExcludingRetainedEarnings
            .Select(e => new { accountId = 0, referenceNumber = e.ReferenceNumber, accountName = e.AccountName, amount = e.Amount })
            .Append(new { accountId = 0, referenceNumber = "0", accountName = "Retained Earnings", amount = sofp.RetainedEarningsEnding })
            .ToList();

        return Ok(new
        {
            success = true,
            hasPeriodSelected = true,
            selectedPeriodName = period.PeriodName,
            asOfDate = sofp.AsOfDate,
            isPostClosing = sofp.IsPostClosing,
            assetAccounts = sofp.Assets.Select(a => new { accountId = 0, referenceNumber = a.ReferenceNumber, accountName = a.AccountName, amount = a.Amount }),
            totalAssets = sofp.TotalAssets,
            liabilityAccounts = sofp.Liabilities.Select(l => new { accountId = 0, referenceNumber = l.ReferenceNumber, accountName = l.AccountName, amount = l.Amount }),
            totalLiabilities = sofp.TotalLiabilities,
            equityAccounts,
            totalEquity = sofp.TotalEquity,
            totalLiabilitiesAndEquity = sofp.TotalLiabilitiesAndEquity,
            isBalanced = sofp.IsBalanced,
        });
    }
}
```

### GeneralLedgersController.cs

```csharp
[HttpGet("permanent")]
    public async Task<IActionResult> GetPermanentGeneralLedger()
    {
        var userId = this.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return this.Unauthorized(new { success = false, message = "User identity invalid." });
        }

        var result = await this.glService.GetPermanentLedgersAsync(userId);
        if (!result.Success || result.Data == null)
        {
            return this.NotFound(new { success = false, hasPeriodSelected = false, message = result.Message });
        }

        return this.Ok(new { success = true, hasPeriodSelected = true, selectedPeriodName = result.Data.SelectedPeriodName, isTemporary = false, accounts = result.Data.Accounts });
    }

    [HttpGet("temporary")]
    public async Task<IActionResult> GetTemporaryGeneralLedger()
    {
        var userId = this.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return this.Unauthorized(new { success = false, message = "User identity invalid." });
        }

        var result = await this.glService.GetTemporaryLedgersAsync(userId);
        if (!result.Success || result.Data == null)
        {
            return this.NotFound(new { success = false, hasPeriodSelected = false, message = result.Message });
        }

        return this.Ok(new
        {
            success = true,
            hasPeriodSelected = true,
            selectedPeriodName = result.Data.SelectedPeriodName,
            isTemporary = true,
            netIncomeBeforeClosing = result.Data.NetIncomeBeforeClosing,
            accounts = result.Data.Accounts,
        });
    }

    [HttpPost("refresh")]
    public async Task<IActionResult> RefreshLedgerData()
    {
        var userId = this.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return this.Unauthorized(new { success = false, message = "User identity invalid." });
        }

        var result = await this.glService.RefreshGeneralLedgersAsync(userId);
        if (!result.Success)
        {
            return this.BadRequest(result);
        }

        return this.Ok(result);
    }

    private
```

### JournalsController.cs

```csharp
[HttpGet("general")]
    public async Task<IActionResult> GetGeneralJournal()
        => await GetJournalAsync("General", "entries");

    // GET /api/v1/reports/journals/adjusting
    [HttpGet("adjusting")]
    public async Task<IActionResult> GetAdjustingJournal()
        => await GetJournalAsync("Adjusting", "entries");

    // GET /api/v1/reports/journals/correcting
    [HttpGet("correcting")]
    public async Task<IActionResult> GetCorrectingJournal()
        => await GetJournalAsync("Correcting", "entries");

    // GET /api/v1/reports/journals/reversing
    [HttpGet("reversing")]
    public async Task<IActionResult> GetReversingJournal()
        => await GetJournalAsync("Reversing", "entries");

    // POST /api/v1/reports/journals/reversing
    [HttpPost("reversing")]
    public async Task<IActionResult> CreateReversingJournal([FromBody] CreateReversingRequest request)
    {
        var userId = User.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return Unauthorized(new { success = false, message = "User identity is invalid or expired." });
        }

        if (request == null || request.AdjustingEntryIds == null || request.AdjustingEntryIds.Count == 0)
        {
            return BadRequest(new { success = false, message = "AdjustingEntryIds is required and cannot be empty." });
        }

        try
        {
            var createdEntries = await _journalsService.CreateReversingAsync(userId, request);

            return Ok(new
            {
                success = true,
                entries = createdEntries
            });
        }
        catch (InvalidOperationException ex)
        {
            return BadRequest(new { success = false, message = ex.Message });
        }
    }

    // GET /api/v1/reports/journals/closing
    [HttpGet("closing")]
    public async Task<IActionResult> GetClosingJournal()
    {
        var userId = User.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return Unauthorized(new { success = false, message = "User identity is invalid or expired." });
        }

        ClosingJournalReportResult result = await _journalsService.GetClosingJournalAsync(userId);

        if (!result.HasPeriodSelected)
        {
            return Ok(new
            {
                success = true,
                hasPeriodSelected = false,
                selectedPeriodName = (string?)null,
                message = "No accounting period selected.",
                isPeriodClosed = false,
                closingJournal = (object?)null,
            });
        }

        if (!result.IsPeriodClosed)
        {
            return Ok(new
            {
                success = true,
                hasPeriodSelected = true,
                selectedPeriodName = result.SelectedPeriodName,
                message = "Accounting period is not closed yet.",
                isPeriodClosed = false,
                closingJournal = (object?)null,
            });
        }

        return Ok(new
        {
            success = true,
            hasPeriodSelected = true,
            selectedPeriodName = result.SelectedPeriodName,
            isPeriodClosed = true,
            closingJournal = new
            {
                netIncome = result.NetIncome,
                retainedEarningsAccountName = result.RetainedEarningsAccountName,
                groups = result.Groups,
            },
        });
    }

    private async Task<IActionResult> GetJournalAsync(string journalType, string listKey)
    {
        var userId = User.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return Unauthorized(new { success = false, message = "User identity is invalid or expired." });
        }

        JournalReportResult result = await _journalsService.GetJournalAsync(userId, journalType);

        var body = new Dictionary<string, object?>
        {
            ["success"] = true,
            ["hasPeriodSelected"] = result.HasPeriodSelected,
            ["selectedPeriodName"] = result.SelectedPeriodName,
        };

        if (!result.HasPeriodSelected)
        {
            body["message"] = "No accounting period selected.";
        }

        if (listKey == "entries")
        {
            body["isPeriodClosed"] = result.IsPeriodClosed;
        }

        body[listKey] = result.Entries;
        if (listKey != "entries")
        {
            body["isPeriodClosed"] = result.IsPeriodClosed;
        }

        return Ok(body);
    }
}
```

### SummaryController.cs

```csharp
[HttpGet]
    public async Task<IActionResult> GetSummary()
    {
        var summary = await this.summaryService.GetSummaryAsync(this.User);
        if (summary == null)
        {
            return this.Unauthorized(new { success = false, message = "User session expired or invalid." });
        }

        var summaryData = new
        {
            selectedPeriodId = summary.SelectedPeriodId,
            totalJournal = summary.TotalJournal,
            activeCoa = summary.ActiveCoa,
            activePeriodName = summary.ActivePeriodName,
            isPeriodOpen = summary.IsPeriodOpen,
        };

        return this.Ok(new
        {
            success = true,
            data = summaryData,
            totalJournal = summary.TotalJournal,
            activeCoa = summary.ActiveCoa,
            activePeriodName = summary.ActivePeriodName,
            isPeriodOpen = summary.IsPeriodOpen,
        });
    }
}
```

### TrialBalancesController.cs

```csharp
[HttpGet]
    public async Task<IActionResult> Get([FromQuery] string? type = "unadjusted")
    {
        var userId = GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return Unauthorized(new { success = false, message = "User identity invalid." });
        }

        var reportType = (type ?? "unadjusted").Trim().ToLowerInvariant().Replace("_", "-");
        if (reportType == "postclosing")
        {
            reportType = "post-closing";
        }

        var title = reportType switch
        {
            "unadjusted" => "Neraca Saldo",
            "adjusted" => "Neraca Saldo Disesuaikan",
            "post-closing" => "Neraca Saldo Pasca-Penutupan",
            _ => null
        };

        if (title == null)
        {
            return BadRequest(new { success = false, message = "type harus unadjusted, adjusted, atau post-closing." });
        }

        var period = await _trialBalancesService.ResolveSelectedPeriodAsync(userId);
        if (period == null)
        {
            return Ok(new
            {
                success = true,
                hasPeriodSelected = false,
                selectedPeriodName = (string?)null,
                reportTitle = title,
                type = reportType,
                totalDebit = 0m,
                totalCredit = 0m,
                isBalanced = true,
                rows = Array.Empty<object>()
            });
        }

        // Post-closing hanya valid untuk periode yang sudah ditutup: jangan generate maupun simpan snapshot.
        if (reportType == "post-closing" && !period.IsClosed)
        {
            return Ok(new
            {
                success = true,
                hasPeriodSelected = true,
                selectedPeriodName = period.PeriodName,
                isPeriodClosed = false,
                message = "Accounting period is not closed yet.",
                reportTitle = title,
                type = reportType,
                totalDebit = 0m,
                totalCredit = 0m,
                isBalanced = true,
                rows = Array.Empty<object>()
            });
        }

        var rows = await _trialBalancesService.BuildTrialBalancesRowsAsync(
            userId,
            period,
            includeAdjusting: reportType != "unadjusted",
            reportType: reportType);

        // Snapshot ke tabel TrialBalance* bersifat pelengkap: kegagalan menyimpan tidak boleh
        // menggagalkan laporan yang sudah berhasil dihitung.
        try
        {
            await _trialBalancesService.SaveSnapshotAsync(reportType, userId, period, rows);
        }
        catch (Exception ex)
        {
            _logger.LogWarning(ex, "Gagal menyimpan snapshot neraca saldo {ReportType} periode {PeriodId}.", reportType, period.Id);
        }

        var totalDebit = rows.Sum(r => r.Debit);
        var totalCredit = rows.Sum(r => r.Credit);

        return Ok(new
        {
            success = true,
            hasPeriodSelected = true,
            selectedPeriodName = period.PeriodName,
            isPeriodClosed = period.IsClosed,
            reportTitle = title,
            type = reportType,
            totalDebit,
            totalCredit,
            isBalanced = Math.Round(totalDebit - totalCredit, 2) == 0,
            rows = rows.Select(r => new
            {
                accountId = r.AccountId,
                referenceNumber = r.ReferenceNumber,
                accountName = r.AccountName,
                type = r.Type,
                role = r.Role ?? string.Empty,
                normalBalanceIsDebit = r.NormalBalanceIsDebit,
                netBalance = r.NetBalance,
                debit = r.Debit,
                credit = r.Credit
            })
        });
    }

    private
```

### WorksheetController.cs

```csharp
[HttpGet]
    public async Task<IActionResult> GetAsync()
    {
        var userId = User.GetCurrentUserId();
        if (userId == Guid.Empty)
        {
            return Unauthorized(new { success = false, message = "User identity is invalid or expired." });
        }

        var result = await _worksheetService.GetWorksheetAsync(userId);
        if (!result.HasPeriodSelected)
        {
            return Ok(new
            {
                success = true,
                hasPeriodSelected = false,
                message = "No accounting period selected.",
                selectedPeriodName = (string?)null,
                rows = Array.Empty<object>(),
                totals = new { },
            });
        }

        // Snapshot ke tabel Worksheet bersifat pelengkap: kegagalan menyimpan tidak boleh
        // menggagalkan kertas kerja yang sudah berhasil dihitung.
        try
        {
            await _worksheetService.SaveSnapshotAsync(userId, result);
        }
        catch (Exception ex)
        {
            _logger.LogWarning(ex, "Gagal menyimpan snapshot worksheet periode {PeriodId}.", result.PeriodId);
        }

        var t = result.Totals;

        // Nama field mengikuti kontrak yang dipakai web dan mobile.
        return Ok(new
        {
            success = true,
            hasPeriodSelected = true,
            selectedPeriodName = result.SelectedPeriodName,
            rows = result.Rows.Select(r => new
            {
                accountId = r.AccountId,
                referenceNumber = r.ReferenceNumber,
                accountName = r.AccountName,
                type = r.Type,
                normalBalanceIsDebit = r.NormalBalanceIsDebit,
                tbDebit = r.UnadjustedDebit,
                tbCredit = r.UnadjustedCredit,
                adjDebit = r.AdjustmentDebit,
                adjCredit = r.AdjustmentCredit,
                adjTbDebit = r.AdjustedDebit,
                adjTbCredit = r.AdjustedCredit,
                isDebit = r.IncomeStatementDebit,
                isCredit = r.IncomeStatementCredit,
                bsDebit = r.FinancialPositionDebit,
                bsCredit = r.FinancialPositionCredit,
            }),
            totals = new
            {
                tbDebit = t.UnadjustedDebit,
                tbCredit = t.UnadjustedCredit,
                adjDebit = t.AdjustmentDebit,
                adjCredit = t.AdjustmentCredit,
                adjTbDebit = t.AdjustedDebit,
                adjTbCredit = t.AdjustedCredit,
                isDebit = t.IncomeStatementDebit,
                isCredit = t.IncomeStatementCredit,
                bsDebit = t.FinancialPositionDebit,
                bsCredit = t.FinancialPositionCredit,
                netIncome = t.NetIncome,
            },
        });
    }
}
```

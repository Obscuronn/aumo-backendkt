-- Jalankan sekali di SQL Editor Neon setelah backend baru ter-deploy.
-- Jurnal koreksi lama tersimpan sebagai General/Adjusting; pindahkan ke jenis Correcting.
UPDATE "GeneralJournal"
SET "JournalType" = 'Correcting'
WHERE "TransactionNumber" LIKE 'CE%'
  AND "SourceJournalEntryId" IS NOT NULL
  AND "JournalType" IN ('General', 'Adjusting');

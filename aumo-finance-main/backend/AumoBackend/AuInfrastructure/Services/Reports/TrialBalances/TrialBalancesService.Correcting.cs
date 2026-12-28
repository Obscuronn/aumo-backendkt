namespace AumoBackend.AuInfrastructure.Services.Reports.TrialBalances;

using AumoBackend.AuDomain.Models;
using Microsoft.EntityFrameworkCore;

public partial class TrialBalancesService
{
    // Neraca saldo belum disesuaikan: jurnal Correcting ikut, kecuali yang mengoreksi jurnal penyesuaian
    // (langsung maupun lewat koreksi berantai), karena jurnal sumbernya juga belum dihitung di sini.
    private async Task<List<GeneralJournal>> LoadUnadjustedLinesAsync(Guid userId, IQueryable<GeneralJournal> linesQuery)
    {
        var lines = await linesQuery
            .Where(l => l.JournalType == "General" || l.JournalType == "Reversing" || l.JournalType == "Correcting")
            .ToListAsync();

        if (lines.All(l => l.JournalType != "Correcting"))
        {
            return lines;
        }

        // Jurnal sumber dapat berasal dari periode lalu, sehingga tidak disaring menurut tanggal.
        var links = await _db.GeneralJournals
            .AsNoTracking()
            .Where(l => l.UserId == userId && (l.JournalType == "Adjusting" || l.JournalType == "Correcting"))
            .Select(l => new { l.JournalEntryId, l.JournalType, l.SourceJournalEntryId })
            .Distinct()
            .ToListAsync();

        var adjustments = links.Where(l => l.JournalType == "Adjusting").Select(l => l.JournalEntryId).ToHashSet();
        bool added;
        do
        {
            added = false;
            foreach (var link in links)
            {
                if (link.SourceJournalEntryId is int sourceId && adjustments.Contains(sourceId))
                {
                    added |= adjustments.Add(link.JournalEntryId);
                }
            }
        }
        while (added);

        return lines.Where(l => l.JournalType != "Correcting" || !adjustments.Contains(l.JournalEntryId)).ToList();
    }
}

namespace AumoBackend.Validators.Queries;

using AumoBackend.AuApplication.ViewModels;
using AumoBackend.Validators.JournalEntry;
using FluentValidation;

public class NextTransactionNumberQueryValidator : AbstractValidator<NextTransactionNumberQuery>
{
    private static readonly DateTime MinEntryDate = new(2000, 1, 1);
    private static readonly DateTime MaxEntryDate = new(2100, 12, 31);

    public NextTransactionNumberQueryValidator()
    {
        this.RuleFor(x => x.JournalType)
            // "Correcting" dibuat lewat route correcting-entry, sehingga tidak termasuk jenis yang diterima form jurnal biasa.
            .Must(t => t == "Correcting" || JournalTypes.IsValidOrEmpty(t))
            .WithMessage("Journal type must be 'General', 'Adjusting', or 'Correcting'.");

        this.RuleFor(x => x.EntryDate)
            .Must(d => d!.Value >= MinEntryDate && d.Value <= MaxEntryDate)
            .When(x => x.EntryDate.HasValue)
            .WithMessage("Entry date is invalid.");
    }
}

##### ​J1.4.624 FIQPending

##### J1.4.624 FIQPending

<div>

    // FIQPending()
    // ============
    // Returns a tuple indicating if there is any pending physical FIQ
    // and if the pending FIQ has superpriority.
    readonly impdef func FIQPending() => (boolean, boolean)
    begin
        return (FALSE, FALSE);
    end;

</div>

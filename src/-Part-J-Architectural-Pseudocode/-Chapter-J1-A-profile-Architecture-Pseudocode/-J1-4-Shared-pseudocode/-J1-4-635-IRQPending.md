##### ​J1.4.635 IRQPending

##### J1.4.635 IRQPending

<div>

    // IRQPending()
    // ============
    // Returns a tuple indicating if there is any pending physical IRQ
    // and if the pending IRQ has superpriority.
    readonly impdef func IRQPending() => (boolean, boolean)
    begin
        return (FALSE, FALSE);
    end;

</div>

##### ​J1.4.660 VirtualIRQPending

##### J1.4.660 VirtualIRQPending

<div>

    // VirtualIRQPending()
    // ===================
    // Returns a tuple indicating if there is any pending virtual IRQ
    // and if the pending IRQ has superpriority.
    readonly impdef func VirtualIRQPending() => (boolean, boolean)
    begin
        return (FALSE, FALSE);
    end;

</div>

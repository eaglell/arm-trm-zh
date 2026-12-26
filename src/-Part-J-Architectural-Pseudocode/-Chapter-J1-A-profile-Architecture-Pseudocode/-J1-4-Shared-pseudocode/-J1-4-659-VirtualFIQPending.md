##### ​J1.4.659 VirtualFIQPending

##### J1.4.659 VirtualFIQPending

<div>

    // VirtualFIQPending()
    // ===================
    // Returns a tuple indicating if there is any pending virtual FIQ
    // and if the pending FIQ has superpriority.
    readonly impdef func VirtualFIQPending() => (boolean, boolean)
    begin
        return (FALSE, FALSE);
    end;

</div>

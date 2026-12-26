##### ​J1.4.629 Hint_StoreShared

##### J1.4.629 Hint_StoreShared

<div>

    // Hint_StoreShared()
    // ==================
    // Provides a hint that if the next instruction is an explicit write it is being waited on by
    // observers and as such the data should propagate to them with minimum latency.
    // A stream value of FALSE indicates KEEP whilst a value of TRUE indicates STRM.
    impdef func Hint_StoreShared(stream : boolean)
    begin
        return;
    end;

</div>

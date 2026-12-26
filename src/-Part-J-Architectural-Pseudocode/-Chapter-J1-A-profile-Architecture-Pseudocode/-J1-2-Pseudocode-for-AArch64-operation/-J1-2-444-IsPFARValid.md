##### ​J1.2.444 IsPFARValid

##### J1.2.444 IsPFARValid

<div>

    // IsPFARValid()
    // =============
    // Determine if faulting PA can be reported.
    impdef func IsPFARValid(fault : FaultRecord) => boolean
    begin
        return !IsAsyncAbort(fault);
    end;

</div>

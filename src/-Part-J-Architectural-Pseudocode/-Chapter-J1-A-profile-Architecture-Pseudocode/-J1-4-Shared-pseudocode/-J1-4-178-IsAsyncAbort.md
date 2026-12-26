##### ​J1.4.178 IsAsyncAbort

##### J1.4.178 IsAsyncAbort

<div>

    // IsAsyncAbort()
    // ==============
    // Returns TRUE if the abort currently being processed is an asynchronous abort, and FALSE
    // otherwise.
    func IsAsyncAbort(statuscode : Fault) => boolean
    begin
        assert statuscode != Fault_None;
        return (statuscode IN {Fault_AsyncExternal, Fault_AsyncParity});
    end;
    // IsAsyncAbort()
    // ==============
    func IsAsyncAbort(fault : FaultRecord) => boolean
    begin
        return IsAsyncAbort(fault.statuscode);
    end;

</div>

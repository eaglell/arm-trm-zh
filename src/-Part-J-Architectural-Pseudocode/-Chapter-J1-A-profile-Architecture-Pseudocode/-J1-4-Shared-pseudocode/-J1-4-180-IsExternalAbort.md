##### ​J1.4.180 IsExternalAbort

##### J1.4.180 IsExternalAbort

<div>

    // IsExternalAbort()
    // =================
    // Returns TRUE if the abort currently being processed is an External abort and FALSE otherwise.
    readonly func IsExternalAbort(statuscode : Fault) => boolean
    begin
        assert statuscode != Fault_None;
        return (statuscode IN {
                  Fault_SyncExternal,
                  Fault_SyncParity,
                  Fault_SyncExternalOnWalk,
                  Fault_SyncParityOnWalk,
                  Fault_AsyncExternal,
                  Fault_AsyncParity
        });
    end;
    // IsExternalAbort()
    // =================
    readonly func IsExternalAbort(fault : FaultRecord) => boolean
    begin
        return IsExternalAbort(fault.statuscode) || fault.gpcf.gpf == GPCF_EABT;
    end;

</div>

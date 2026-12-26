##### ​J1.4.182 IsExternalSyncAbort

##### J1.4.182 IsExternalSyncAbort

<div>

    // IsExternalSyncAbort()
    // =====================
    // Returns TRUE if the abort currently being processed is an external
    // synchronous abort and FALSE otherwise.
    readonly func IsExternalSyncAbort(statuscode : Fault) => boolean
    begin
        assert statuscode != Fault_None;
        if IsFeatureImplemented(FEAT_RAS) then
            assert ! statuscode IN {Fault_SyncParity, Fault_SyncParityOnWalk};
        end;
        return (statuscode IN {
                  Fault_SyncExternal,
                  Fault_SyncParity,
                  Fault_SyncExternalOnWalk,
                  Fault_SyncParityOnWalk
        });
    end;
    // IsExternalSyncAbort()
    // =====================
    readonly func IsExternalSyncAbort(fault : FaultRecord) => boolean
    begin
        return IsExternalSyncAbort(fault.statuscode) || fault.gpcf.gpf == GPCF_EABT;
    end;

</div>

##### ​J1.4.181 IsExternalAbortOnWalk

##### J1.4.181 IsExternalAbortOnWalk

<div>

    // IsExternalAbortOnWalk()
    // =======================
    pure func IsExternalAbortOnWalk(fault : FaultRecord) => boolean
    begin
        assert fault.statuscode != Fault_None;
        return fault.statuscode IN {Fault_SyncExternalOnWalk, Fault_SyncParityOnWalk};
    end;

</div>

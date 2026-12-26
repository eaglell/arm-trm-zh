##### ​J1.4.246 ExtAbortToAArch64

##### J1.4.246 ExtAbortToAArch64

<div>

    // ExtAbortToAArch64()
    // ===================
    // Returns TRUE if synchronous exception is being taken to an Exception level using AArch64_
    func ExtAbortToAArch64(fault : FaultRecord) => boolean
    begin
        assert IsExternalSyncAbort(fault.statuscode);
        return !ELUsingAArch32(SyncExternalAbortTarget(fault));
    end;

</div>

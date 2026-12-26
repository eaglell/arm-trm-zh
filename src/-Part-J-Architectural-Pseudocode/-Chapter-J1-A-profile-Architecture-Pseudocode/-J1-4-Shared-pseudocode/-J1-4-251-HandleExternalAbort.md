##### ​J1.4.251 HandleExternalAbort

##### J1.4.251 HandleExternalAbort

<div>

    // HandleExternalAbort()
    // =====================
    // Takes a Synchronous/Asynchronous abort based on fault.
    func HandleExternalAbort(memretstatus : PhysMemRetStatus, iswrite : boolean,
                             memaddrdesc : AddressDescriptor, size : integer,
                             accdesc : AccessDescriptor)
    begin
        assert (memretstatus.statuscode IN {Fault_SyncExternal, Fault_AsyncExternal} ||
               (!IsFeatureImplemented(FEAT_RAS) && memretstatus.statuscode IN {Fault_SyncParity,
                                                                               Fault_AsyncParity}));
        let fault : FaultRecord = ExternalFault(memretstatus, iswrite, memaddrdesc, size, accdesc);
        ExternalAbort(fault);
    end;

</div>

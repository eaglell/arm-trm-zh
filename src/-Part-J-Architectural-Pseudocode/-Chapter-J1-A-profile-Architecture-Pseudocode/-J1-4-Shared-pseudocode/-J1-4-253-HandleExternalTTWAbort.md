##### ​J1.4.253 HandleExternalTTWAbort

##### J1.4.253 HandleExternalTTWAbort

<div>

    // HandleExternalTTWAbort()
    // ========================
    // Take Asynchronous abort or update FaultRecord for Translation Table Walk
    // based on PhysMemRetStatus.
    func HandleExternalTTWAbort(memretstatus : PhysMemRetStatus, iswrite : boolean,
                                memaddrdesc : AddressDescriptor,
                                accdesc : AccessDescriptor, size : integer,
                                input_fault : FaultRecord) => FaultRecord
    begin
        var output_fault : FaultRecord = input_fault;
        output_fault.extflag    = memretstatus.extflag;
        output_fault.statuscode = memretstatus.statuscode;
        if (IsExternalSyncAbort(output_fault) &&
              ((IsFeatureImplemented(FEAT_RASv2) && ExtAbortToAArch64(output_fault) &&
                PEErrorState(output_fault) IN {ErrorState_UC, ErrorState_UEU}) ||
               !IsExternalAbortTakenSynchronously(memretstatus, iswrite, memaddrdesc,
                                                  size, accdesc))) then
            if output_fault.statuscode == Fault_SyncParity then
                output_fault.statuscode = Fault_AsyncParity;
            else
                output_fault.statuscode = Fault_AsyncExternal;
            end;
        end;
        // If a synchronous fault is on a translation table walk, then update the fault type.
        if IsExternalSyncAbort(output_fault) then
            if output_fault.statuscode == Fault_SyncParity then
                output_fault.statuscode = Fault_SyncParityOnWalk;
            else
                output_fault.statuscode = Fault_SyncExternalOnWalk;
            end;
        end;
        if IsFeatureImplemented(FEAT_RAS) then
            output_fault.merrorstate = memretstatus.merrorstate;
        end;
        if !IsExternalSyncAbort(output_fault) then
            PendSErrorException(output_fault);
            output_fault.statuscode = Fault_None;
        end;
        output_fault.paddress = memaddrdesc.paddress;
        return output_fault;
    end;

</div>

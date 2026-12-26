##### ​J1.2.128 AArch64_Abort

##### J1.2.128 AArch64_Abort

<div>

    // AArch64_Abort()
    // ===============
    // Abort and Debug exception handling in an AArch64 translation regime.
    func AArch64_Abort(fault : FaultRecord)
    begin
        if IsDebugException(fault) then
            if fault.accessdesc.acctype == AccessType_IFETCH then
                if UsingAArch32() && fault.debugmoe == DebugException_VectorCatch then
                    AArch64_VectorCatchException(fault);
                else
                    AArch64_BreakpointException(fault);
                end;
            else
                AArch64_WatchpointException(fault);
            end;
        elsif fault.gpcf.gpf != GPCF_None && ReportAsGPCException(fault) then
            TakeGPCException(fault);
        elsif fault.statuscode == Fault_TagCheck then
            AArch64_RaiseTagCheckFault(fault);
        elsif IsExternalAbort(fault) && !IsExternalSyncAbort(fault) then
            PendSErrorException(fault);
        elsif fault.accessdesc.acctype == AccessType_IFETCH then
            AArch64_InstructionAbort(fault);
        else
            AArch64_DataAbort(fault);
        end;
    end;

</div>

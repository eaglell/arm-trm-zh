##### ​J1.2.190
AArch64_InstructionSyndromeValid

##### J1.2.190 AArch64_InstructionSyndromeValid

<div>

    // AArch64_InstructionSyndromeValid()
    // ==================================
    // Returns TRUE if ESR_ELx.ISV is ‘1’ for the given Fault.
    readonly func AArch64_InstructionSyndromeValid(fault : FaultRecord) => boolean
    begin
        if !fault.accessdesc.lowestaddress then
            return FALSE;
        end;
        if fault.s2fs1walk then
            return FALSE;
        end;
        if IsFeatureImplemented(FEAT_RAS) && IsExternalSyncAbort(fault) then
            return FALSE;
        end;
        if fault.accessdesc.ls64 then
            return fault.statuscode IN {Fault_AccessFlag, Fault_Translation, Fault_Permission};
        end;
        if fault.accessdesc.acctype == AccessType_GCS then
            return FALSE;
        end;
        if (IsFeatureImplemented(FEAT_EAESR) && !IsSecondStage(fault) &&
              fault.statuscode IN {Fault_AccessFlag, Fault_Translation, Fault_Permission}) then
            return TRUE;
        end;
        if IsSecondStage(fault) then
            return (!IsExternalAbortOnWalk(fault) ||
                    ImpDefBool(“ISV on second stage translation table walk”));
        end;
        return FALSE;
    end;

</div>

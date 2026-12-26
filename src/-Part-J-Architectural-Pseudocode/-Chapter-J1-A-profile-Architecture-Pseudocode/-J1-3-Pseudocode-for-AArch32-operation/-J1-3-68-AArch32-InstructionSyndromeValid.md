##### ​J1.3.68
AArch32_InstructionSyndromeValid

##### J1.3.68 AArch32_InstructionSyndromeValid

<div>

    // AArch32_InstructionSyndromeValid()
    // ==================================
    // Returns TRUE if ESR_ELx.ISV is ‘1’ for the given Fault.
    func AArch32_InstructionSyndromeValid(fault : FaultRecord) => boolean
    begin
        if IsSecondStage(fault) && !fault.s2fs1walk then
            return (!IsExternalSyncAbort(fault) ||
                   (!IsFeatureImplemented(FEAT_RAS) && IsExternalAbortOnWalk(fault) &&
                      ImpDefBool(“ISV on second stage translation table walk”)));
        end;
        return FALSE;
    end;

</div>

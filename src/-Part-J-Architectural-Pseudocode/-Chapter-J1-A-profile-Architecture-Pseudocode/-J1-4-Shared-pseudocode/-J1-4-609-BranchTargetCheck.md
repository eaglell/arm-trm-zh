##### ​J1.4.609 BranchTargetCheck

##### J1.4.609 BranchTargetCheck

<div>

    // BranchTargetCheck()
    // ===================
    // This function is executed checks if the current instruction is a valid target for a branch
    // taken into, or inside, a guarded page. It is executed on every cycle once the current
    // instruction has been decoded and the values of InGuardedPage and BTypeCompatible have been
    // determined for the current instruction.
    func BranchTargetCheck()
    begin
        assert IsFeatureImplemented(FEAT_BTI) && !UsingAArch32();
        // The branch target check considers the following state variables:
        // * InGuardedPage, which is evaluated during instruction fetch.
        // * BTypeCompatible, which is evaluated during instruction decode.
        if Halted() then
            return;
        elsif IsZero(PSTATE.BTYPE) then
            return;
        elsif InGuardedPage && !BTypeCompatible then
            let pc : bits(64) = ThisInstrAddr{64}();
            AArch64_BranchTargetException(pc[51:0]);
        end;
    end;

</div>

##### ​J1.2.313 CheckSPAlignment

##### J1.2.313 CheckSPAlignment

<div>

    // CheckSPAlignment()
    // ==================
    // Check correct stack pointer alignment for AArch64 state.
    func CheckSPAlignment()
    begin
        let sp : bits(64) = SP{64}();
        var stack_align_check : boolean;
        if PSTATE.EL == EL0 then
            stack_align_check = (SCTLR_ELx().SA0 != ‘0’);
        else
            stack_align_check = (SCTLR_ELx().SA != ‘0’);
        end;
        if stack_align_check && sp != AlignDownSize(sp, 16) then
            AArch64_SPAlignmentFault();
        end;
        return;
    end;

</div>

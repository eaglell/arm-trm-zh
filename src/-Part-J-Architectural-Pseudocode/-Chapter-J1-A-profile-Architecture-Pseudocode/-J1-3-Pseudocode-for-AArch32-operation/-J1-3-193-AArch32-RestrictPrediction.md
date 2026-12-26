##### ​J1.3.193
AArch32_RestrictPrediction

##### J1.3.193 AArch32_RestrictPrediction

<div>

    // AArch32_RestrictPrediction()
    // ============================
    // Clear all predictions in the context.
    func AArch32_RestrictPrediction(val : bits(32), restriction : RestrictType)
    begin
        var c : ExecutionCntxt;
        let target_el : bits(2) = val[25:24];
        // If the target EL is not implemented or the instruction is executed at an
        // EL lower than the specified level, the instruction is treated as a NOP.
        if !HaveEL(target_el) || UInt(target_el) > UInt(PSTATE.EL) then ExecuteAsNOP(); end;
        let ns : bit  = val[26];
        let nse : bit = ARBITRARY : bit;
        let ss : SecurityState = TargetSecurityState(ns, nse);
        c.security  = ss;
        c.target_el = target_el;
        if EL2Enabled() then
            if PSTATE.EL IN {EL0, EL1} then
                c.is_vmid_valid = TRUE;
                c.all_vmid      = FALSE;
                c.vmid          = VMID();
            elsif target_el IN {EL0, EL1} then
                c.is_vmid_valid = TRUE;
                c.all_vmid      = val[27] == ‘1’;
                c.vmid          = ZeroExtend{MAX_VMIDBITS}(val[23:16]);// Only valid if  val[27] == ‘0’
            else
                c.is_vmid_valid = FALSE;
            end;
        else
            c.is_vmid_valid = FALSE;
        end;
        if PSTATE.EL == EL0 then
            c.is_asid_valid = TRUE;
            c.all_asid      = FALSE;
            c.asid          = ASID();
        elsif target_el == EL0 then
            c.is_asid_valid = TRUE;
            c.all_asid      = val[8] == ‘1’;
            c.asid          = ZeroExtend{MAX_ASIDBITS}(val[7:0]);      // Only valid if  val[8] == ‘0’
        else
            c.is_asid_valid = FALSE;
        end;
        c.restriction = restriction;
        RESTRICT_PREDICTIONS(c);
    end;

</div>

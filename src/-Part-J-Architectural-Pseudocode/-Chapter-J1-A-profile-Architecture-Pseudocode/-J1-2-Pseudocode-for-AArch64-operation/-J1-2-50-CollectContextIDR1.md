##### ​J1.2.50 CollectContextIDR1

##### J1.2.50 CollectContextIDR1

<div>

    // CollectContextIDR1()
    // ====================
    func CollectContextIDR1() => boolean
    begin
        if !StatisticalProfilingEnabled() then return FALSE; end;
        if PSTATE.EL == EL2 then return FALSE; end;
        if EL2Enabled() && HCR_EL2().TGE == ‘1’ then return FALSE; end;
        return PMSCR_EL1().CX == ‘1’;
    end;

</div>

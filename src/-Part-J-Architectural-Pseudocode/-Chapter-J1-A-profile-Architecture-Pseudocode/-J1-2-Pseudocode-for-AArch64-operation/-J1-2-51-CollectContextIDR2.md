##### ​J1.2.51 CollectContextIDR2

##### J1.2.51 CollectContextIDR2

<div>

    // CollectContextIDR2()
    // ====================
    func CollectContextIDR2() => boolean
    begin
        if !StatisticalProfilingEnabled() then return FALSE; end;
        if !EL2Enabled() then return FALSE; end;
        return PMSCR_EL2().CX == ‘1’;
    end;

</div>

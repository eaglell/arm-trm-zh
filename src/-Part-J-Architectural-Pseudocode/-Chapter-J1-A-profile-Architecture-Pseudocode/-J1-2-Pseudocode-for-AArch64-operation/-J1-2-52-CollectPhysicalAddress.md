##### ​J1.2.52 CollectPhysicalAddress

##### J1.2.52 CollectPhysicalAddress

<div>

    // CollectPhysicalAddress()
    // ========================
    func CollectPhysicalAddress() => boolean
    begin
        if !StatisticalProfilingEnabled() then return FALSE; end;
        let (owning_ss, owning_el) : (SecurityState, bits(2)) = ProfilingBufferOwner();
        if HaveEL(EL2) && (owning_ss != SS_Secure || IsSecureEL2Enabled()) then
            return PMSCR_EL2().PA == ‘1’ && (owning_el == EL2 || PMSCR_EL1().PA == ‘1’);
        else
            return PMSCR_EL1().PA == ‘1’;
        end;
    end;

</div>

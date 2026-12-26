##### ​J1.2.61 ProfilingBufferEnabled

##### J1.2.61 ProfilingBufferEnabled

<div>

    // ProfilingBufferEnabled()
    // ========================
    readonly func ProfilingBufferEnabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_SPE) then
            return FALSE;
        end;
        let (-, owning_el) : (SecurityState, bits(2)) = ProfilingBufferOwner();
        return !ELUsingAArch32(owning_el) && PMBLIMITR_EL1().E == ‘1’;
    end;

</div>

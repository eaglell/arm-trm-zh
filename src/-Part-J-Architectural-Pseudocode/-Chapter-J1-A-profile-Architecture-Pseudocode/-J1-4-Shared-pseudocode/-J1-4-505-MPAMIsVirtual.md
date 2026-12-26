##### ​J1.4.505 MPAMIsVirtual

##### J1.4.505 MPAMIsVirtual

<div>

    // MPAMIsVirtual()
    // ===============
    // If FEAT_MPAMv2 is not implemented, returns TRUE if MPAM is configured to be virtual
    // at the given el.
    func MPAMIsVirtual(el : bits(2), mpamdata : MPAMdata) => boolean
    begin
        if IsFeatureImplemented(FEAT_MPAMv2) then return FALSE; end;
        return (MPAMIDR_EL1().HAS_HCR == ‘1’ && EL2Enabled() &&
                ((el == EL0 && MPAMHCR_EL2().EL0_VPMEN == ‘1’ && !ELIsInHost(EL0)) ||
                 (el == EL1 && MPAMHCR_EL2().EL1_VPMEN == ‘1’)));
    end;

</div>

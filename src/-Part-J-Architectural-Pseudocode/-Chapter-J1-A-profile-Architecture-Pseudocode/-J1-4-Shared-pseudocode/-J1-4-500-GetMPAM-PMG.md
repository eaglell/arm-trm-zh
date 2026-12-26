##### ​J1.4.500 GetMPAM_PMG

##### J1.4.500 GetMPAM_PMG

<div>

    // GetMPAM_PMG()
    // =============
    // Returns a PMG.
    // if mpamdata.sm is TRUE then PMG is from MPAMSM_EL1.
    // If mpamdata.ind is TRUE and alternative id is enabled, then the PMG is from MPAMn_ELx.altPMG.
    // Otherwise, PMG is from MPAMn_ELx.
    func GetMPAM_PMG(MPAMn : bits(2), mpamdata : MPAMdata) => PMGType
    begin
        if mpamdata.sm then
            return (if IsFeatureImplemented(FEAT_MPAMv2) then MPAMSM_EL1().PMG
                                                         else ZeroExtend{16}(MPAMSM_EL1().PMG_D));
        end;
        if (IsFeatureImplemented(FEAT_MPAMv2_ALT_ID) && mpamdata.ind &&
              MPAMIDR_EL1().HAS_INSTR_ALT_ID == ‘1’) then
            case MPAMn of
                when ‘11’ =>
                    if MPAMCTL_EL3().EN_ALT_IPMG == ‘1’ then
                        return MPAM3_EL3().altPMG;
                    else
                        return MPAM3_EL3().PMG;
                    end;
                when ‘10’ =>
                    if !EL2Enabled() then
                        return DEFAULT_PMG;
                    elsif MPAMCTL_EL2().EN_ALT_IPMG == ‘1’ then
                        return MPAM2_EL2().altPMG;
                    else
                        return MPAM2_EL2().PMG;
                    end;
                when ‘01’ =>
                    if MPAMCTL_EL1().EN_ALT_IPMG == ‘1’ then
                        return MPAM1_EL1().altPMG;
                    else
                        return MPAM1_EL1().PMG;
                    end;
                when ‘00’ =>
                    if ((ELIsInHost(EL0) && MPAMCTL_EL2().EN_ALT_IPMG_EL0 == ‘1’) ||
                          (!ELIsInHost(EL0) && MPAMCTL_EL1().EN_ALT_IPMG_EL0 == ‘1’)) then
                        return MPAM0_EL1().altPMG;
                    else
                        return MPAM0_EL1().PMG;
                    end;
            end;
        end;
        if IsFeatureImplemented(FEAT_MPAMv2) then
            case MPAMn of
                when ‘11’ => return MPAM3_EL3().PMG;
                when ‘10’ => return (if EL2Enabled() then MPAM2_EL2().PMG else DEFAULT_PMG);
                when ‘01’ => return MPAM1_EL1().PMG;
                when ‘00’ => return MPAM0_EL1().PMG;
            end;
        end;
        if mpamdata.ind then
            case MPAMn of
                when ‘11’=>
                    return ZeroExtend{16}(MPAM3_EL3().PMG_I);
                when ‘10’ =>
                    return (if EL2Enabled() then ZeroExtend{16}(MPAM2_EL2().PMG_I) else DEFAULT_PMG);
                when ‘01’ =>
                    return ZeroExtend{16}(MPAM1_EL1().PMG_I);
                when ‘00’ =>
                    return ZeroExtend{16}(MPAM0_EL1().PMG_I);
            end;
        else
            case MPAMn of
                when ‘11’ =>
                    return ZeroExtend{16}(MPAM3_EL3().PMG_D);
                when ‘10’ =>
                    return (if EL2Enabled() then ZeroExtend{16}(MPAM2_EL2().PMG_D) else DEFAULT_PMG);
                when ‘01’ =>
                    return ZeroExtend{16}(MPAM1_EL1().PMG_D);
                when ‘00’ =>
                    return ZeroExtend{16}(MPAM0_EL1().PMG_D);
            end;
        end;
    end;

</div>

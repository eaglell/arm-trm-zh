##### ​J1.4.498 GetMPAM_PARTID

##### J1.4.498 GetMPAM_PARTID

<div>

    // GetMPAM_PARTID()
    // ================
    // Returns a PARTID
    // If mpamdata.sm is TRUE then PARTID is from MPAMSM_EL1.
    // If mpamdata.ind is TRUE and alternative ID is enabled then PARTID is from MPAMn_ELx.altPARTID.
    // Otherwise, the PARTID is from MPAMn_ELx.
    func GetMPAM_PARTID(MPAMn : bits(2), mpamdata : MPAMdata) => PARTIDType
    begin
        if mpamdata.sm then
            return (if IsFeatureImplemented(FEAT_MPAMv2) then MPAMSM_EL1().PARTID
                                                         else MPAMSM_EL1().PARTID_D);
        end;
        if (IsFeatureImplemented(FEAT_MPAMv2_ALT_ID) && mpamdata.ind &&
              MPAMIDR_EL1().HAS_INSTR_ALT_ID == ‘1’) then
            case MPAMn of
                when ‘11’ =>
                    if MPAMCTL_EL3().EN_ALT_IPARTID == ‘1’ then
                        return MPAM3_EL3().altPARTID;
                    else
                        return MPAM3_EL3().PARTID;
                    end;
                when ‘10’ =>
                    if !EL2Enabled() then
                        return DEFAULT_PARTID;
                    elsif MPAMCTL_EL2().EN_ALT_IPARTID == ‘1’ then
                        return MPAM2_EL2().altPARTID;
                    else
                        return MPAM2_EL2().PARTID;
                    end;
                when ‘01’ =>
                    if MPAMCTL_EL1().EN_ALT_IPARTID == ‘1’ then
                        return MPAM1_EL1().altPARTID;
                    else
                        return MPAM1_EL1().PARTID;
                    end;
                when ‘00’ =>
                    if ((ELIsInHost(EL0) && MPAMCTL_EL2().EN_ALT_IPARTID_EL0 == ‘1’) ||
                          (!ELIsInHost(EL0) && MPAMCTL_EL1().EN_ALT_IPARTID_EL0 == ‘1’)) then
                        return MPAM0_EL1().altPARTID;
                    else
                        return MPAM0_EL1().PARTID;
                    end;
            end;
        end;
        if IsFeatureImplemented(FEAT_MPAMv2) then
            case MPAMn of
                when ‘11’ => return MPAM3_EL3().PARTID;
                when ‘10’ => return (if EL2Enabled() then MPAM2_EL2().PARTID else DEFAULT_PARTID);
                when ‘01’ => return MPAM1_EL1().PARTID;
                when ‘00’ => return MPAM0_EL1().PARTID;
            end;
        end;
        if mpamdata.ind then
            case MPAMn of
                when ‘11’ => return MPAM3_EL3().PARTID_I;
                when ‘10’ => return (if EL2Enabled() then MPAM2_EL2().PARTID_I else DEFAULT_PARTID);
                when ‘01’ => return MPAM1_EL1().PARTID_I;
                when ‘00’ => return MPAM0_EL1().PARTID_I;
            end;
        else
            case MPAMn of
                when ‘11’ => return MPAM3_EL3().PARTID_D;
                when ‘10’ => return (if EL2Enabled() then MPAM2_EL2().PARTID_D else DEFAULT_PARTID);
                when ‘01’ => return MPAM1_EL1().PARTID_D;
                when ‘00’ => return MPAM0_EL1().PARTID_D;
            end;
        end;
    end;

</div>

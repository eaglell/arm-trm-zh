##### ​J1.4.542 EffectiveHCR_EL2_NVx

##### J1.4.542 EffectiveHCR_EL2_NVx

<div>

    // EffectiveHCR_EL2_NVx()
    // ======================
    // Returns the Effective value of HCR_EL2().[NV2,NV1,NV].
    readonly func EffectiveHCR_EL2_NVx() => bits(3)
    begin
        if !EL2Enabled() || !IsFeatureImplemented(FEAT_NV) then
            return ‘000’;
        end;
        var nv1 : bit = HCR_EL2().NV1;
        if (!IsFeatureImplemented(FEAT_E2H0) &&
              ImpDefBool(“HCR_EL2.NV1 is implemented as RAZ”)) then
            nv1 = ‘0’;
        end;
        if HCR_EL2().NV == ‘0’ then
            if nv1 == ‘1’ then
                case ConstrainUnpredictable(Unpredictable_NVNV1) of
                    when Constraint_NVNV1_00 => return ‘000’;
                    when Constraint_NVNV1_01 => return ‘010’;
                    when Constraint_NVNV1_11 => return ‘011’;
                end;
            else
                return ‘000’;
            end;
        end;
        if !IsFeatureImplemented(FEAT_NV2) then
            return ‘0’ :: nv1 :: ‘1’;
        end;
        var nv2 : bit = HCR_EL2().NV2;
        if (nv2 == ‘0’ && ImpDefBool(
              “Programming HCR_EL2.<NV,NV2> to ‘10’ behaves as ‘11’”)) then
            nv2 = ‘1’;
        end;
        return nv2 :: nv1 :: ‘1’;
    end;
    constant VMID_NONE : bits(MAX_VMIDBITS) = Zeros{MAX_VMIDBITS};
    constant ASID_NONE : bits(MAX_ASIDBITS) = Zeros{MAX_ASIDBITS};

</div>

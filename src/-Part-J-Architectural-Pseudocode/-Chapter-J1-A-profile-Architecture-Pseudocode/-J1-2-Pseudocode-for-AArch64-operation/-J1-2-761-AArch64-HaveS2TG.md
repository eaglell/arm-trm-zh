##### ​J1.2.761 AArch64_HaveS2TG

##### J1.2.761 AArch64_HaveS2TG

<div>

    // AArch64_HaveS2TG()
    // ==================
    // Determine whether the given translation granule is supported for stage 2
    func AArch64_HaveS2TG(tgx : TGx) => boolean
    begin
        assert HaveEL(EL2);
        if IsFeatureImplemented(FEAT_GTG) then
            case tgx of
                when TGx_4KB  => return IsFeatureImplemented(FEAT_S2TGran4K);
                when TGx_16KB => return IsFeatureImplemented(FEAT_S2TGran16K);
                when TGx_64KB => return IsFeatureImplemented(FEAT_S2TGran64K);
            end;
        else
            return AArch64_HaveS1TG(tgx);
        end;
    end;

</div>

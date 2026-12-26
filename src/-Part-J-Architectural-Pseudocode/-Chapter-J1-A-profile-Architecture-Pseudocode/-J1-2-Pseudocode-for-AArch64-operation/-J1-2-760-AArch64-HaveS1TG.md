##### ​J1.2.760 AArch64_HaveS1TG

##### J1.2.760 AArch64_HaveS1TG

<div>

    // AArch64_HaveS1TG()
    // ==================
    // Determine whether the given translation granule is supported for stage 1
    readonly func AArch64_HaveS1TG(tgx : TGx) => boolean
    begin
        case tgx of
            when TGx_4KB  => return IsFeatureImplemented(FEAT_TGran4K);
            when TGx_16KB => return IsFeatureImplemented(FEAT_TGran16K);
            when TGx_64KB => return IsFeatureImplemented(FEAT_TGran64K);
        end;
    end;

</div>

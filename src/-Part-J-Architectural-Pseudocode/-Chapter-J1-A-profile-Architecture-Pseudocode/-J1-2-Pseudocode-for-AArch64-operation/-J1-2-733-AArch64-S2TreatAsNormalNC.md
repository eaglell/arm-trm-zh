##### ​J1.2.733 AArch64_S2TreatAsNormalNC

##### J1.2.733 AArch64_S2TreatAsNormalNC

<div>

    // AArch64_S2TreatAsNormalNC()
    // ===========================
    // Returns TRUE if stage 2 memory attributes should be treated as Normal Non-cacheable
    readonly func AArch64_S2TreatAsNormalNC(walkstate : TTWState, walkparams : S2TTWParams,
                                   accdesc : AccessDescriptor) => boolean
    begin
        return ((accdesc.acctype == AccessType_TTW &&
                   walkstate.memattrs.memtype == MemType_Device &&
                   (walkparams.ptw == ‘0’ || EffectiveTGE() == ‘1’)) ||
                (accdesc.acctype == AccessType_IFETCH &&
                   (walkstate.memattrs.memtype == MemType_Device || !S2ICacheEnabled())) ||
                (accdesc.acctype != AccessType_IFETCH &&
                   walkstate.memattrs.memtype == MemType_Normal && !S2DCacheEnabled()));
    end;

</div>

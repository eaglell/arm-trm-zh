##### ​J1.2.731 AArch64_S1TreatAsNormalNC

##### J1.2.731 AArch64_S1TreatAsNormalNC

<div>

    // AArch64_S1TreatAsNormalNC()
    // ===========================
    // Returns TRUE if stage 1 memory attributes should be treated as Normal Non-Cacheable
    readonly func AArch64_S1TreatAsNormalNC(walkstate : TTWState, regime : Regime,
                                   accdesc : AccessDescriptor) => boolean
    begin
        return ((accdesc.acctype == AccessType_IFETCH &&
                  (walkstate.memattrs.memtype == MemType_Device || !AArch64_S1ICacheEnabled(regime))) ||
               (accdesc.acctype != AccessType_IFETCH &&
                  !AArch64_S1DCacheEnabled(regime) && walkstate.memattrs.memtype == MemType_Normal));
    end;

</div>

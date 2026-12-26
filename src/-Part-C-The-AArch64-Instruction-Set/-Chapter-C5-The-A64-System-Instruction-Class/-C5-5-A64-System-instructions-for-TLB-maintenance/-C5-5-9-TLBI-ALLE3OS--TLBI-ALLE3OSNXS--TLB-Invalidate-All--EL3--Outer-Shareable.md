##### ​C5.5.9
TLBI ALLE3OS, TLBI ALLE3OSNXS, TLB Invalidate All, EL3, Outer
Shareable

##### C5.5.9 TLBI ALLE3OS, TLBI ALLE3OSNXS, TLB Invalidate All, EL3, Outer Shareable

The TLBI ALLE3OS, TLBI ALLE3OSNXS characteristics are:

Purpose  
If EL3 is implemented, invalidates cached copies of translation table entries from TLBs that meet all the following requirements:

- The entry is a stage 1 translation table entry, from any level of the translation table walk.

- The entry would be required to translate an address using the EL3 translation regime.

The invalidation applies to all PEs in the same Outer Shareable shareability domain as the PE that executes this System instruction.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, the nXS variant of this System instruction is defined.

It is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the TLBI System instruction with the nXS qualifier invalidates TLB entries with the XS attribute set to 1.

The TLBI System instruction without the nXS qualifier waits for all memory accesses using in-scope old translation information to complete before it is considered complete.

The TLBI System instruction with the nXS qualifier is considered complete when the subset of these memory accesses with XS attribute set to 0 are complete.

<!-- -->

Configuration  
This instruction is present only when FEAT_TLBIOS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBI ALLE3OS, TLBI ALLE3OSNXS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TLBI ALLE3OS, TLBI ALLE3OSNXS is a 64-bit System instruction.

###### Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Xt\> is ignored.

###### Executing TLBI ALLE3OS, TLBI ALLE3OSNXS

The Rt field should be set to `'11111'`. If the Rt field is not set to `'11111'`, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction behaves as if the Rt field is set to `'11111'`.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `TLBI ALLE3OS{, <Xt>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'1000'` | `'0001'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_TLBIOS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL3) then
            return;
        else
            AArch64_TLBI_ALL(SecurityStateAtEL(EL3), Regime_EL3, Broadcast_OSH, TLBI_AllAttr, X{64}(t));
        end;
    end;

###### `When FEAT_XS is implemented TLBI ALLE3OSNXS{, <Xt>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'1001'` | `'0001'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_TLBIOS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_XS) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL3) then
            return;
        else
            AArch64_TLBI_ALL(SecurityStateAtEL(EL3), Regime_EL3, Broadcast_OSH, TLBI_ExcludeXS, X{64}(t));
        end;
    end;

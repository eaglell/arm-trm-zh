##### ​J1.2.282 AArch64_IC

##### J1.2.282 AArch64_IC

<div>

    // AArch64_IC()
    // ============
    // Perform Instruction Cache Operation.
    func AArch64_IC(opscope : CacheOpScope)
    begin
        let regval : bits(64) = ARBITRARY : bits(64);
        AArch64_IC(regval, opscope);
    end;
    // AArch64_IC()
    // ============
    // Perform Instruction Cache Operation.
    func AArch64_IC(regval : bits(64), opscope_in : CacheOpScope)
    begin
        var cache : CacheRecord;
        var opscope : CacheOpScope = opscope_in;
        cache.acctype   = AccessType_IC;
        cache.cachetype = CacheType_Instruction;
        cache.cacheop   = CacheOp_Invalidate;
        cache.opscope   = opscope;
        if opscope IN {CacheOpScope_ALLU,
                       CacheOpScope_ALLUIS_CnP,
                       CacheOpScope_ALLUIS} then
            let ss : SecurityState = SecurityStateAtEL(PSTATE.EL);
            cache.cpas = CPASAtSecurityState(ss);
            opscope = AArch64_EffectiveOpScope(opscope);
            case opscope of
                when CacheOpScope_ALLU =>
                    cache.shareability = Shareability_NSH;
                when CacheOpScope_ALLUIS =>
                    cache.shareability = Shareability_ISH;
                    // When executed at EL1, if the Effective value of HCRX_EL2.VTLBIDEn is ‘1’,
                    // then the operation is broadcast to the set of PEs selected by VTLBID0_EL2.TD0.
                    // Otherwise, the operation is broadcast to all PEs in the Shareability domain.
                    cache.domains = TLBIDomains(Broadcast_ISH, Zeros{16});
                when CacheOpScope_ALLUIS_CnP =>
                    cache.shareability = Shareability_ISH;
                    cache.domains = DEFAULT_TLBI_DOMAIN;
                otherwise =>
                    unreachable;
            end;
            cache.regval = regval;
            CACHE_OP(cache);
        else
            assert opscope == CacheOpScope_PoU;
            if EL2Enabled() && !IsInHost() then
                if PSTATE.EL IN {EL0, EL1} then
                    cache.is_vmid_valid = TRUE;
                    cache.vmid          = VMID();
                else
                    cache.is_vmid_valid = FALSE;
                end;
            else
                cache.is_vmid_valid = FALSE;
            end;
            if PSTATE.EL == EL0 then
                cache.is_asid_valid = TRUE;
                cache.asid          = ASID();
            else
                cache.is_asid_valid = FALSE;
            end;
            let accdesc : AccessDescriptor = CreateAccDescIC(cache);
            let aligned : boolean = TRUE;
            let size : integer = ImpDefInt(“IC operation size”);
            assert IsPow2(size) && size >= 2^(UInt(CTR_EL0().IminLine) + 2) && size <= 2048;
            let vaddress : bits(64) = AlignDownSize{64}(regval, size as AddressSize);
            cache.vaddress = vaddress;
            var memaddrdesc : AddressDescriptor = AArch64_TranslateAddress(vaddress, accdesc,
                                                                           aligned, size);
            if IsFault(memaddrdesc) then
                memaddrdesc.fault.vaddress = regval;
                AArch64_Abort(memaddrdesc.fault);
            end;
            cache.cpas         = CPASAtPAS(memaddrdesc.paddress.paspace);
            cache.paddress     = memaddrdesc.paddress;
            cache.shareability = memaddrdesc.memattrs.shareability;
            if memaddrdesc.memattrs.shareability == Shareability_OSH then
                cache.shareability = Shareability_ISH;
            end;
            if memaddrdesc.memattrs.shareability != Shareability_NSH then
                // If the Effective value of HCRX_EL2().VTLBIDEn is ‘1’, the invalidation is broadcast
                // to the set of PEs in the Inner shareable domain selected by VTLBID0_EL2().TD0 when
                // executed at EL1, or at EL0 when HCR_EL2().TGE is 0.
                cache.domains = TLBIDomains(Broadcast_ISH, Zeros{16});
            end;
            CACHE_OP(cache);
        end;
        return;
    end;

</div>

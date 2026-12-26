##### ​J1.3.191
AArch32_IC

##### J1.3.191 AArch32_IC

<div>

    // AArch32_IC()
    // ============
    // Perform Instruction Cache Operation.
    func AArch32_IC(opscope : CacheOpScope)
    begin
        let regval : bits(32) = ARBITRARY : bits(32);
        AArch32_IC(regval, opscope);
    end;
    // AArch32_IC()
    // ============
    // Perform Instruction Cache Operation.
    func AArch32_IC(regval : bits(32), opscope : CacheOpScope)
    begin
        var cache : CacheRecord;
        cache.acctype   = AccessType_IC;
        cache.cachetype = CacheType_Instruction;
        cache.cacheop   = CacheOp_Invalidate;
        cache.opscope   = opscope;
        cache.security  = SecurityStateAtEL(PSTATE.EL);
        if opscope IN {CacheOpScope_ALLU, CacheOpScope_ALLUIS} then
            if (opscope == CacheOpScope_ALLUIS ||
                  AArch32_EffectiveBroadcast(Broadcast_NSH) == Broadcast_ForcedISH) then
                cache.shareability = Shareability_ISH;
            else
                cache.shareability = Shareability_NSH;
            end;
            cache.regval = ZeroExtend{64}(regval);
            CACHE_OP(cache);
        else
            assert opscope == CacheOpScope_PoU;
            if EL2Enabled() then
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
            cache.shareability = Shareability_NSH;
            let accdesc : AccessDescriptor = CreateAccDescIC(cache);
            let aligned : boolean = TRUE;
            let size : integer = ImpDefInt(“IC operation size”);
            assert IsPow2(size) && size >= 2^(UInt(CTR().IminLine) + 2) && size <= 2048;
            let vaddress : bits(32) = AlignDownSize{32}(regval, size as AddressSize);
            cache.vaddress = ZeroExtend{64}(vaddress);
            let memaddrdesc : AddressDescriptor = AArch32_TranslateAddress(vaddress, accdesc,
                                                                           aligned, size);
            if IsFault(memaddrdesc) then
                AArch32_Abort(memaddrdesc.fault);
            end;
            cache.paddress = memaddrdesc.paddress;
            CACHE_OP(cache);
        end;
        return;
    end;

</div>

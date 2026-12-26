##### ​J1.3.188
AArch32_DC

##### J1.3.188 AArch32_DC

<div>

    // AArch32_DC()
    // ============
    // Perform Data Cache Operation.
    func AArch32_DC(regval : bits(32), cacheop : CacheOp, opscope : CacheOpScope)
    begin
        var cache : CacheRecord;
        cache.acctype   = AccessType_DC;
        cache.cacheop   = cacheop;
        cache.opscope   = opscope;
        cache.cachetype = CacheType_Data;
        cache.security  = SecurityStateAtEL(PSTATE.EL);
        if opscope == CacheOpScope_SetWay then
            cache.shareability = Shareability_NSH;
            cache.(setnum, waynum, level) = DecodeSW(ZeroExtend{64}(regval), CacheType_Data);
            if (cacheop == CacheOp_Invalidate && PSTATE.EL == EL1 && EL2Enabled() &&
                  ((!ELUsingAArch32(EL2) &&
                     (HCR_EL2().SWIO == ‘1’ || EffectiveHCR_EL2_DC()::HCR_EL2().VM != ‘00’)) ||
                     (ELUsingAArch32(EL2) && (HCR().SWIO == ‘1’ || HCR().[DC, VM] != ‘00’)))) then
                cache.cacheop = CacheOp_CleanInvalidate;
            end;
            CACHE_OP(cache);
            return;
        end;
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
        var vaddress : bits(32) = regval;
        var size : integer = 0;        // by default no watchpoint address
        if cacheop == CacheOp_Invalidate then
            size     = DataCacheWatchpointSize();
            vaddress = AlignDownSize{32}(regval, size as AddressSize);
        end;
        cache.vaddress = ZeroExtend{64}(vaddress);
        let aligned : boolean               = TRUE;
        let accdesc : AccessDescriptor      = CreateAccDescDC(cache);
        var memaddrdesc : AddressDescriptor = AArch32_TranslateAddress(vaddress, accdesc,
                                                                       aligned, size);
        if IsFault(memaddrdesc) then
            memaddrdesc.fault.vaddress = ZeroExtend{64}(regval);
            AArch32_Abort(memaddrdesc.fault);
        end;
        cache.paddress = memaddrdesc.paddress;
        if opscope == CacheOpScope_PoC then
            cache.shareability = memaddrdesc.memattrs.shareability;
        else
            cache.shareability = Shareability_NSH;
        end;
        if (cacheop == CacheOp_Invalidate && PSTATE.EL == EL1 && EL2Enabled() &&
              ((!ELUsingAArch32(EL2) && (EffectiveHCR_EL2_DC()::HCR_EL2().VM != ‘00’)) ||
                 (ELUsingAArch32(EL2) && HCR().[DC, VM] != ‘00’))) then
            cache.cacheop = CacheOp_CleanInvalidate;
        end;
        CACHE_OP(cache);
        return;
    end;

</div>

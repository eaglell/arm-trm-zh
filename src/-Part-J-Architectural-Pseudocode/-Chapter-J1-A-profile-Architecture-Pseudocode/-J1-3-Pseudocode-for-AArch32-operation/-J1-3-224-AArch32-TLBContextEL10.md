##### ​J1.3.224 AArch32_TLBContextEL10

##### J1.3.224 AArch32_TLBContextEL10

<div>

    // AArch32_TLBContextEL10()
    // ========================
    // Gather translation context for accesses under EL10 regime
    // (PL10 when EL3 is A64) to match against TLB entries
    func AArch32_TLBContextEL10(ss : SecurityState, va : bits(32)) => TLBContext
    begin
        var tlbcontext : TLBContext;
        var ttbcr : TTBCR_Type;
        var ttbr0 : TTBR0_Type;
        var ttbr1 : TTBR1_Type;
        var contextidr : CONTEXTIDR_Type;
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            ttbcr      = TTBCR_NS();
            ttbr0      = TTBR0_NS();
            ttbr1      = TTBR1_NS();
            contextidr = CONTEXTIDR_NS();
        else
            ttbcr      = TTBCR();
            ttbr0      = TTBR0();
            ttbr1      = TTBR1();
            contextidr = CONTEXTIDR();
        end;
        tlbcontext.ss     = ss;
        tlbcontext.regime = Regime_EL10;
        if AArch32_EL2Enabled(ss) then
            tlbcontext.vmid = ZeroExtend{MAX_VMIDBITS}(VTTBR().VMID);
        end;
        if ttbcr.EAE == ‘1’ then
            if ttbcr.A1 == ‘0’ then
                tlbcontext.asid = ZeroExtend{MAX_ASIDBITS}(ttbr0.ASID);
            else
                tlbcontext.asid = ZeroExtend{MAX_ASIDBITS}(ttbr1.ASID);
            end;
        else
            tlbcontext.asid = ZeroExtend{MAX_ASIDBITS}(contextidr.ASID);
        end;
        tlbcontext.tg = TGx_4KB;
        tlbcontext.ia = ZeroExtend{64}(va);
        if IsFeatureImplemented(FEAT_TTCNP) && ttbcr.EAE == ‘1’ then
            if AArch32_GetVARange(va, ttbcr.T0SZ, ttbcr.T1SZ) == VARange_LOWER then
                tlbcontext.cnp = ttbr0.CnP;
            else
                tlbcontext.cnp = ttbr1.CnP;
            end;
        else
            tlbcontext.cnp = ‘0’;
        end;
        return tlbcontext;
    end;

</div>

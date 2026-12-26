##### ​J1.3.183 AArch32_TLBI_VAA

##### J1.3.183 AArch32_TLBI_VAA

<div>

    // AArch32_TLBI_VAA()
    // ==================
    // Invalidate by VA all stage 1 TLB entries in the indicated broadcast domain
    // matching the indicated VMID (where regime supports VMID) and all ASID in the indicated regime
    // with the indicated security state.
    // VA and related parameters are derived from Rt.
    // Note: stage 1 and stage 2 combined entries are in the scope of this operation.
    func AArch32_TLBI_VAA(security : SecurityState, regime : Regime, vmid : bits(MAX_VMIDBITS),
                          broadcast_in : Broadcast, level : TLBILevel, attr_in : TLBIMemAttr,
                          Rt : bits(32))
    begin
        assert PSTATE.EL IN {EL3, EL2, EL1};
        var attr : TLBIMemAttr = attr_in;
        let broadcast : Broadcast = AArch32_EffectiveBroadcast(broadcast_in);
        if ExcludeXS() then
            attr = TLBI_ExcludeXS;
        end;
        var r : TLBIRecord;
        r.op           = TLBIOp_VAA;
        r.from_aarch64 = FALSE;
        r.security     = security;
        r.regime       = regime;
        r.vmid         = vmid;
        r.use_vmid     = UseVMID(regime);
        r.level        = level;
        r.attr         = attr;
        r.address      = Zeros{32} :: Rt[31:12] :: Zeros{12};
        TLBI(r);
        if broadcast != Broadcast_NSH then BroadcastTLBI(broadcast, r); end;
        return;
    end;

</div>

##### ​J1.3.181 AArch32_TLBI_IPAS2

##### J1.3.181 AArch32_TLBI_IPAS2

<div>

    // AArch32_TLBI_IPAS2()
    // ====================
    // Invalidate by IPA all stage 2 only TLB entries in the indicated broadcast
    // domain matching the indicated VMID in the indicated regime with the indicated security state.
    // Note: stage 1 and stage 2 combined entries are not in the scope of this operation.
    // IPA and related parameters of the are derived from Rt.
    func AArch32_TLBI_IPAS2(security : SecurityState, regime : Regime, vmid : bits(MAX_VMIDBITS),
                            broadcast : Broadcast, level : TLBILevel, attr : TLBIMemAttr, Rt : bits(32))
    begin
        assert PSTATE.EL IN {EL3, EL2};
        assert security == SS_NonSecure;
        var r : TLBIRecord;
        r.op           = TLBIOp_IPAS2;
        r.from_aarch64 = FALSE;
        r.security     = security;
        r.regime       = regime;
        r.vmid         = vmid;
        r.use_vmid     = TRUE;
        r.level        = level;
        r.attr         = attr;
        r.address      = Zeros{24} :: Rt[27:0] :: Zeros{12};
        r.ipaspace     = PAS_NonSecure;
        TLBI(r);
        if broadcast != Broadcast_NSH then BroadcastTLBI(broadcast, r); end;
        return;
    end;

</div>

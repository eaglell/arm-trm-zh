##### ​J1.2.751 AArch64_S2InitialTTWState

##### J1.2.751 AArch64_S2InitialTTWState

<div>

    // AArch64_S2InitialTTWState()
    // ===========================
    // Set properties of first access to translation tables in stage 2
    func AArch64_S2InitialTTWState(ss : SecurityState, walkparams : S2TTWParams) => TTWState
    begin
        var walkstate : TTWState;
        var tablebase : FullAddress;
        var ttbr : bits(128);
        ttbr = ZeroExtend{128}(VTTBR_EL2());
        case ss of
            when SS_NonSecure => tablebase.paspace = PAS_NonSecure;
            when SS_Realm     => tablebase.paspace = PAS_Realm;
        end;
        tablebase.address = AArch64_S2TTBaseAddress{128}(walkparams, tablebase.paspace, ttbr);
        walkstate.baseaddress = tablebase;
        walkstate.level       = AArch64_S2StartLevel(walkparams);
        walkstate.istable     = TRUE;
        walkstate.memattrs    = WalkMemAttrs(walkparams.sh, walkparams.irgn, walkparams.orgn);
        return walkstate;
    end;

</div>

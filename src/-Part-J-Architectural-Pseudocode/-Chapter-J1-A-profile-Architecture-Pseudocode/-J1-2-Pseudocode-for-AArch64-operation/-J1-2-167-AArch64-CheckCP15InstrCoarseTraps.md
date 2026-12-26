##### ​J1.2.167
AArch64_CheckCP15InstrCoarseTraps

##### J1.2.167 AArch64_CheckCP15InstrCoarseTraps

<div>

    // AArch64_CheckCP15InstrCoarseTraps()
    // ===================================
    // Check for coarse-grained AArch32 traps to System registers in the
    // coproc=0b1111 encoding space by HSTR_EL2, HCR_EL2, and SCTLR_ELx.
    func AArch64_CheckCP15InstrCoarseTraps(CRn : integer, nreg : integer, CRm : integer)
    begin
        let trapped_encoding : boolean = ((CRn == 9  && CRm IN {0..2, 5..8}) ||
                                          (CRn == 10 && CRm IN {0, 1, 4, 8}) ||
                                          (CRn == 11 && CRm IN {0..8, 15}));
        // Check for MRC and MCR disabled by SCTLR_EL1.TIDCP.
        if (IsFeatureImplemented(FEAT_TIDCP1) && PSTATE.EL == EL0 && !IsInHost() &&
               !ELUsingAArch32(EL1) && SCTLR_EL1().TIDCP == ‘1’ && trapped_encoding) then
            if EL2Enabled() && HCR_EL2().TGE == ‘1’ then
                AArch64_AArch32SystemAccessTrap(EL2, 0x3);
            else
                AArch64_AArch32SystemAccessTrap(EL1, 0x3);
            end;
        end;
        // Check for coarse-grained Hyp traps
        if PSTATE.EL IN {EL0, EL1} && EL2Enabled() then
            // Check for MRC and MCR disabled by SCTLR_EL2.TIDCP.
            if (IsFeatureImplemented(FEAT_TIDCP1) && PSTATE.EL == EL0 && IsInHost() &&
                  SCTLR_EL2().TIDCP == ‘1’ && trapped_encoding) then
                AArch64_AArch32SystemAccessTrap(EL2, 0x3);
            end;
            let major : integer = if nreg == 1 then CRn else CRm;
            // Check for MCR, MRC, MCRR, and MRRC disabled by HSTR_EL2().CRn/HSTR().CRm
            // and MRC and MCR disabled by HCR_EL2.TIDCP.
            if ((!IsInHost() && ! major IN {4, 14} && HSTR_EL2()[major] == ‘1’) ||
                    (HCR_EL2().TIDCP == ‘1’ && nreg == 1 && trapped_encoding)) then
                if (PSTATE.EL == EL0 &&
                        ImpDefBool(“UNDEF unallocated CP15 access at EL0”)) then
                    Undefined();
                end;
                AArch64_AArch32SystemAccessTrap(EL2, 0x3);
            end;
        end;
    end;

</div>

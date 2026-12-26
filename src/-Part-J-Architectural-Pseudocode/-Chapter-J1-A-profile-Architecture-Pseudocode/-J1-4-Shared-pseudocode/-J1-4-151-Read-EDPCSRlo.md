##### ​J1.4.151 Read_EDPCSRlo

##### J1.4.151 Read_EDPCSRlo

<div>

    // Read_EDPCSRlo()
    // ===============
    func Read_EDPCSRlo(memory_mapped : boolean) => bits(32)
    begin
        // The Software lock is OPTIONAL.
        let update : boolean = !memory_mapped || EDLSR().SLK == ‘0’;// Software locked: no side-effects
        var sample : bits(32);
        if pc_sample.valid then
            sample = pc_sample.pc[31:0];
            if update then
                if IsFeatureImplemented(FEAT_VHE) && EDSCR().SC2 == ‘1’ then
                    EDPCSR().SC2_1.EDPCSRhi  = (if pc_sample.rw == ‘0’ then Zeros{24}
                                                else pc_sample.pc[55:32]);
                    EDPCSR().EL              = pc_sample.el;
                    EDPCSR().NS              = (if pc_sample.ss == SS_Secure then ‘0’ else ‘1’);
                else
                    EDPCSR().SC2_0.EDPCSRhi  = (if pc_sample.rw == ‘0’ then Zeros{32}
                                                else pc_sample.pc[63:32]);
                end;
                EDCIDSR() = pc_sample.contextidr;
                if ((IsFeatureImplemented(FEAT_VHE) || IsFeatureImplemented(FEAT_Debugv8p2)) &&
                      EDSCR().SC2 == ‘1’) then
                    EDVIDSR() = (if pc_sample.has_el2 then pc_sample.contextidr_el2
                                 else ARBITRARY : bits(32));
                else
                    EDVIDSR().VMID = (if pc_sample.has_el2 && pc_sample.el IN {EL1, EL0}
                                      then pc_sample.vmid else Zeros{MAX_VMIDBITS});
                    EDVIDSR().NS = (if pc_sample.ss == SS_Secure then ‘0’ else ‘1’);
                    EDVIDSR().E2 = (if pc_sample.el == EL2 then ‘1’ else ‘0’);
                    EDVIDSR().E3 = (if pc_sample.el == EL3 then ‘1’ else ‘0’) AND pc_sample.rw;
                    // The conditions for setting HV are not specified if PCSRhi is zero.
                    // An example implementation may be “pc_sample.rw”.
                    EDVIDSR().HV = (if !IsZero(EDPCSR().SC2_0.EDPCSRhi) then ‘1’
                                    else ImpDefBit(“0 or 1”));
                end;
            end;
        else
            sample = Ones{32};
            if update then
                EDPCSR()[63:32] = ARBITRARY : bits(32);
                EDCIDSR() = ARBITRARY : bits(32);
                EDVIDSR() = ARBITRARY : bits(32);
            end;
        end;
        return sample;
    end;

</div>

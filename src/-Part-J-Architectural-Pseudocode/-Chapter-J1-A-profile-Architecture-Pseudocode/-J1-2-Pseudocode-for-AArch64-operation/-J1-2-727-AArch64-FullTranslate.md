##### ​J1.2.727 AArch64_FullTranslate

##### J1.2.727 AArch64_FullTranslate

<div>

    // AArch64_FullTranslate()
    // =======================
    // Address translation as specified by VMSA
    // Alignment check NOT due to memory type is expected to be done before translation
    func AArch64_FullTranslate(va : bits(64), size : integer, accdesc : AccessDescriptor,
                               aligned : boolean) => AddressDescriptor
    begin
        let regime : Regime = TranslationRegime(accdesc.el);
        var fault : FaultRecord = NoFault(accdesc, va);
        var ipa : AddressDescriptor;
        (fault, ipa) = AArch64_S1Translate(fault, regime, va, size, aligned, accdesc);
        if fault.statuscode != Fault_None then
            return CreateFaultyAddressDescriptor(fault);
        end;
        if accdesc.ss == SS_Realm then
            assert EL2Enabled();
        end;
        if regime == Regime_EL10 && EL2Enabled() then
            let s1aarch64 : boolean = TRUE;
            var pa : AddressDescriptor;
            (fault, pa) = AArch64_S2Translate(fault, ipa, s1aarch64, aligned, accdesc);
            if fault.statuscode != Fault_None then
                return CreateFaultyAddressDescriptor(fault);
            else
                return pa;
            end;
        else
            return ipa;
        end;
    end;

</div>

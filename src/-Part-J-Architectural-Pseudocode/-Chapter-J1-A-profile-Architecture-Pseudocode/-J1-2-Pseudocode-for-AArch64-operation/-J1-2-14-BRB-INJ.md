##### ​J1.2.14 BRB_INJ

##### J1.2.14 BRB_INJ

<div>

    // BRB_INJ()
    // =========
    // Called to perform manual injection of branch records.
    func BRB_INJ()
    begin
        UpdateBranchRecordBuffer(BRBINFINJ_EL1().CCU, BRBINFINJ_EL1().CC,
                                 BRBINFINJ_EL1().TYPE, BRBINFINJ_EL1().EL,
                                 BRBINFINJ_EL1().MPRED, BRBINFINJ_EL1().VALID, BRBSRCINJ_EL1().ADDRESS,
                                 BRBTGTINJ_EL1().ADDRESS);
        BRBINFINJ_EL1() = ARBITRARY : bits(64);
        BRBSRCINJ_EL1() = ARBITRARY : bits(64);
        BRBTGTINJ_EL1() = ARBITRARY : bits(64);
        if ConstrainUnpredictableBool(Unpredictable_BRBFILTRATE) then
            PMUEvent(PMU_EVENT_BRB_FILTRATE);
        end;
    end;

</div>

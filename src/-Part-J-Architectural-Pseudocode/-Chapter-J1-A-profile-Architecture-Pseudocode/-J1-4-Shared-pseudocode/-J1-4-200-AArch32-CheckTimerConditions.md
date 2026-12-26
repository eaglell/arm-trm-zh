##### ​J1.4.200
AArch32_CheckTimerConditions

##### J1.4.200 AArch32_CheckTimerConditions

<div>

    // AArch32_CheckTimerConditions()
    // ==============================
    // Checking timer conditions for all A32 timer registers
    func AArch32_CheckTimerConditions()
    begin
        var status : boolean;
        var offset : bits(64);
        offset = Zeros{64};
        assert !HaveAArch64();
        if HaveEL(EL3) then
            status = IsTimerConditionMet(offset, CNTP_CVAL_S(), CNTP_CTL_S().ENABLE,
                                         CNTP_CTL_S().IMASK, InterruptID_CNTPS);
            CNTP_CTL_S().ISTATUS = if status then ‘1’ else ‘0’;
            status = IsTimerConditionMet(offset, CNTP_CVAL_NS(), CNTP_CTL_NS().ENABLE,
                                         CNTP_CTL_NS().IMASK, InterruptID_CNTP);
            CNTP_CTL_NS().ISTATUS = if status then ‘1’ else ‘0’;
        else
            status = IsTimerConditionMet(offset, CNTP_CVAL(),
                                         CNTP_CTL().ENABLE, CNTP_CTL().IMASK, InterruptID_CNTP);
            CNTP_CTL().ISTATUS = if status then ‘1’ else ‘0’;
        end;
        if HaveEL(EL2) then
            status = IsTimerConditionMet(offset, CNTHP_CVAL(),
                                         CNTHP_CTL().ENABLE, CNTHP_CTL().IMASK, InterruptID_CNTHP);
            CNTHP_CTL().ISTATUS = if status then ‘1’ else ‘0’;
        end;
        status = IsTimerConditionMet(CNTVOFF_EL2(), CNTV_CVAL_EL0(),
                                     CNTV_CTL_EL0().ENABLE, CNTV_CTL_EL0().IMASK, InterruptID_CNTV);
        CNTV_CTL_EL0().ISTATUS = if status then ‘1’ else ‘0’;
        return;
    end;

</div>

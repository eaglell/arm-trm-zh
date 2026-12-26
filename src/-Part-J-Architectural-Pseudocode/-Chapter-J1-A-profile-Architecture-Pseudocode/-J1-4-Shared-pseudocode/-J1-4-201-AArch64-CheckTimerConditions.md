##### ​J1.4.201
AArch64_CheckTimerConditions

##### J1.4.201 AArch64_CheckTimerConditions

<div>

    // AArch64_CheckTimerConditions()
    // ==============================
    // Checking timer conditions for all A64 timer registers
    func AArch64_CheckTimerConditions()
    begin
        var status : boolean;
        var offset : bits(64);
        var imask : bit;
        let ss : SecurityState = CurrentSecurityState();
        if (IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && !ELIsInHost(EL0) &&
              CNTHCTL_EL2().ECV == ‘1’ && SCR_EL3().ECVEn == ‘1’) then
            offset = CNTPOFF_EL2();
        else
            offset = Zeros{64};
        end;
        imask = CNTP_CTL_EL0().IMASK;
        if (IsFeatureImplemented(FEAT_RME) && ss IN {SS_Root, SS_Realm} &&
                CNTHCTL_EL2().CNTPMASK == ‘1’) then
            imask = ‘1’;
        end;
        status = IsTimerConditionMet(offset, CNTP_CVAL_EL0(),
                                     CNTP_CTL_EL0().ENABLE, imask, InterruptID_CNTP);
        CNTP_CTL_EL0().ISTATUS = if status then ‘1’ else ‘0’;
        if ((HaveEL(EL3) || (HaveEL(EL2) && !IsFeatureImplemented(FEAT_SEL2)))) then
            status = IsTimerConditionMet(Zeros{64}, CNTHP_CVAL_EL2(), CNTHP_CTL_EL2().ENABLE,
                                         CNTHP_CTL_EL2().IMASK, InterruptID_CNTHP);
            CNTHP_CTL_EL2().ISTATUS = if status then ‘1’ else ‘0’;
        end;
        if HaveEL(EL2) && IsFeatureImplemented(FEAT_SEL2) then
            status = IsTimerConditionMet(Zeros{64}, CNTHPS_CVAL_EL2(), CNTHPS_CTL_EL2().ENABLE,
                                         CNTHPS_CTL_EL2().IMASK, InterruptID_CNTHPS);
            CNTHPS_CTL_EL2().ISTATUS = if status then ‘1’ else ‘0’;
        end;
        status = IsTimerConditionMet(Zeros{64}, CNTPS_CVAL_EL1(), CNTPS_CTL_EL1().ENABLE,
                                     CNTPS_CTL_EL1().IMASK, InterruptID_CNTPS);
        CNTPS_CTL_EL1().ISTATUS = if status then ‘1’ else ‘0’;
        imask = CNTV_CTL_EL0().IMASK;
        if (IsFeatureImplemented(FEAT_RME) && ss IN {SS_Root, SS_Realm} &&
                CNTHCTL_EL2().CNTVMASK == ‘1’) then
            imask = ‘1’;
        end;
        status = IsTimerConditionMet(CNTVOFF_EL2(), CNTV_CVAL_EL0(),
                                     CNTV_CTL_EL0().ENABLE, imask, InterruptID_CNTV);
        CNTV_CTL_EL0().ISTATUS = if status then ‘1’ else ‘0’;
        if ((IsFeatureImplemented(FEAT_VHE) && (HaveEL(EL3) || !IsFeatureImplemented(FEAT_SEL2)))) then
            status = IsTimerConditionMet(Zeros{64}, CNTHV_CVAL_EL2(), CNTHV_CTL_EL2().ENABLE,
                                         CNTHV_CTL_EL2().IMASK, InterruptID_CNTHV);
            CNTHV_CTL_EL2().ISTATUS = if status then ‘1’ else ‘0’;
        end;
        if (IsFeatureImplemented(FEAT_SEL2) && IsFeatureImplemented(FEAT_VHE)) then
            status = IsTimerConditionMet(Zeros{64}, CNTHVS_CVAL_EL2(), CNTHVS_CTL_EL2().ENABLE,
                                         CNTHVS_CTL_EL2().IMASK, InterruptID_CNTHVS);
            CNTHVS_CTL_EL2().ISTATUS = if status then ‘1’ else ‘0’;
        end;
        return;
    end;

</div>

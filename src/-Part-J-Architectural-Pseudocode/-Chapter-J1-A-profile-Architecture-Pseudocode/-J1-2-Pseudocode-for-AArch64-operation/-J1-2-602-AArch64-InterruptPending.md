##### ​J1.2.602 AArch64_InterruptPending

##### J1.2.602 AArch64_InterruptPending

<div>

    // AArch64_InterruptPending()
    // ==========================
    // Returns TRUE if there are any pending physical, virtual, or delegated
    // interrupts, and FALSE otherwise.
    func AArch64_InterruptPending() => boolean
    begin
        let (irq_pending, -) : (boolean, boolean) = IRQPending();
        let (fiq_pending, -) : (boolean, boolean) = FIQPending();
        let pending_physical_interrupt : boolean = (irq_pending || fiq_pending ||
                                                       IsPhysicalSErrorPending());
        var pending_virtual_interrupt : boolean = FALSE;
        let (impdef_virq_pending, -) : (boolean, boolean) = VirtualIRQPending();
        let (impdef_vfiq_pending, -) : (boolean, boolean) = VirtualFIQPending();
        if EL2Enabled() && PSTATE.EL IN {EL0, EL1} && HCR_EL2().TGE == ‘0’ then
            let virq_pending : boolean = (HCR_EL2().IMO == ‘1’ && (impdef_virq_pending ||
                                             HCR_EL2().VI == ‘1’));
            let vfiq_pending : boolean = (HCR_EL2().FMO == ‘1’ && (impdef_vfiq_pending ||
                                             HCR_EL2().VF == ‘1’));
            let vsei_pending : boolean = ((HCR_EL2().AMO == ‘1’ ||
                                           (IsFeatureImplemented(FEAT_DoubleFault2) &&
                                             IsHCRXEL2Enabled() && HCRX_EL2().TMEA == ‘1’)) &&
                                           (IsVirtualSErrorPending() || HCR_EL2().VSE == ‘1’));
            pending_virtual_interrupt = vsei_pending || virq_pending || vfiq_pending;
        end;
        let pending_delegated_interrupt : boolean = (IsFeatureImplemented(FEAT_E3DSE) &&
                                                     PSTATE.EL != EL3 &&
                                                     EffectiveSCR_EL3_EnDSE() == ‘1’ &&
                                                     SCR_EL3().DSE == ‘1’);
        return pending_physical_interrupt || pending_virtual_interrupt || pending_delegated_interrupt;
    end;

</div>

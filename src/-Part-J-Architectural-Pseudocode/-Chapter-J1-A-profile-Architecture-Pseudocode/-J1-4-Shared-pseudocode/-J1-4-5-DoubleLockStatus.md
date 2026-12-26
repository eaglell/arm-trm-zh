##### ​J1.4.5 DoubleLockStatus

##### J1.4.5 DoubleLockStatus

<div>

    // DoubleLockStatus()
    // ==================
    // Returns the state of the OS Double Lock.
    //    FALSE if OSDLR_EL1.DLK == 0 or DBGPRCR_EL1.CORENPDRQ == 1 or the PE is in Debug state.
    //    TRUE if OSDLR_EL1.DLK == 1 and DBGPRCR_EL1.CORENPDRQ == 0 and the PE is in Non-debug state.
    func DoubleLockStatus() => boolean
    begin
        if !IsFeatureImplemented(FEAT_DoubleLock) then
            return FALSE;
        end;
        if ELUsingAArch32(EL1) then
            return DBGOSDLR().DLK == ‘1’ && DBGPRCR().CORENPDRQ == ‘0’ && !Halted();
        else
            return OSDLR_EL1().DLK == ‘1’ && DBGPRCR_EL1().CORENPDRQ == ‘0’ && !Halted();
        end;
    end;

</div>

##### ​J1.4.90 CheckOSUnlockCatch

##### J1.4.90 CheckOSUnlockCatch

<div>

    // CheckOSUnlockCatch()
    // ====================
    // Called on unlocking the OS Lock to pend an OS Unlock Catch debug event
    func CheckOSUnlockCatch()
    begin
        if ((IsFeatureImplemented(FEAT_DoPD) && CTIDEVCTL().OSUCE == ‘1’) ||
              (!IsFeatureImplemented(FEAT_DoPD) && EDECR().OSUCE == ‘1’)) then
            if !Halted() then EDESR().OSUC = ‘1’; end;
        end;
    end;

</div>

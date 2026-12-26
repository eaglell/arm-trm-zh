##### ​J1.4.685 IsSecureBelowEL3

##### J1.4.685 IsSecureBelowEL3

<div>

    // IsSecureBelowEL3()
    // ==================
    // Return TRUE if an Exception level below EL3 is in Secure state
    // or would be following an exception return to that level.
    //
    // That is, if at AArch64 EL3 or in AArch32 Monitor mode, whether an
    // exception return would pass to Secure or Non-secure state.
    readonly func IsSecureBelowEL3() => boolean
    begin
        if HaveEL(EL3) then
            return if !HaveAArch64() then SCR().NS == ‘0’ else SCR_EL3().NS == ‘0’;
        elsif HaveEL(EL2) && (!IsFeatureImplemented(FEAT_SEL2) || !HaveAArch64()) then
            // If Secure EL2 is not an architecture option then we must be Non-secure.
            return FALSE;
        else
            // TRUE if PE is Secure or FALSE if Non-secure.
            return SecureOnlyImplementation();
        end;
    end;

</div>

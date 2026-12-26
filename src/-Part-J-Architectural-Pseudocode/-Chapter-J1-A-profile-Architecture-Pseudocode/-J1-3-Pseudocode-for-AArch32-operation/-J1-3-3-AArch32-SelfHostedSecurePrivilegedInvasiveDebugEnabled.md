##### ​J1.3.3
AArch32_SelfHostedSecurePrivilegedInvasiveDebugEnabled

##### J1.3.3 AArch32_SelfHostedSecurePrivilegedInvasiveDebugEnabled

<div>

    // AArch32_SelfHostedSecurePrivilegedInvasiveDebugEnabled()
    // ========================================================
    func AArch32_SelfHostedSecurePrivilegedInvasiveDebugEnabled() => boolean
    begin
        // The definition of this function is IMPLEMENTATION DEFINED.
        // In the recommended interface, AArch32_SelfHostedSecurePrivilegedInvasiveDebugEnabled returns
        // the state of the (DBGEN AND SPIDEN) signal.
        if !HaveEL(EL3) && NonSecureOnlyImplementation() then return FALSE; end;
        return DBGEN == HIGH && SPIDEN == HIGH;
    end;

</div>

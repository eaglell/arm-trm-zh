##### ​J1.2.39
AArch64_GenerateDebugExceptions

##### J1.2.39 AArch64_GenerateDebugExceptions

<div>

    // AArch64_GenerateDebugExceptions()
    // =================================
    func AArch64_GenerateDebugExceptions() => boolean
    begin
        let ss : SecurityState = CurrentSecurityState();
        return AArch64_GenerateDebugExceptionsFrom(PSTATE.EL, ss, PSTATE.D);
    end;

</div>

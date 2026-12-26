##### ​J1.3.8
AArch32_GenerateDebugExceptions

##### J1.3.8 AArch32_GenerateDebugExceptions

<div>

    // AArch32_GenerateDebugExceptions()
    // =================================
    func AArch32_GenerateDebugExceptions() => boolean
    begin
        let ss : SecurityState = CurrentSecurityState();
        return AArch32_GenerateDebugExceptionsFrom(PSTATE.EL, ss);
    end;

</div>

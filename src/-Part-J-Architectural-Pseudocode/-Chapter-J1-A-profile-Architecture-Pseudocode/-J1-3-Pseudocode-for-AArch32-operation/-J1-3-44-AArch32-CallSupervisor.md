##### ​J1.3.44 AArch32_CallSupervisor

##### J1.3.44 AArch32_CallSupervisor

<div>

    // AArch32_CallSupervisor()
    // ========================
    // Calls the Supervisor
    noreturn func AArch32_CallSupervisor(immediate_in : bits(16))
    begin
        var immediate : bits(16) = immediate_in;
        if CurrentCond() != ‘1110’ then
            immediate = ARBITRARY : bits(16);
        end;
        if AArch32_GeneralExceptionsToAArch64() then
            AArch64_CallSupervisor(immediate);
        else
            AArch32_TakeSVCException(immediate);
        end;
    end;

</div>

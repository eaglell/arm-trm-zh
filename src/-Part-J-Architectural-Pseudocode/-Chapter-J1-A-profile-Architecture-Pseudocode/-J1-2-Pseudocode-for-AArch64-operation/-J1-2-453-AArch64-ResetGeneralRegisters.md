##### ​J1.2.453
AArch64_ResetGeneralRegisters

##### J1.2.453 AArch64_ResetGeneralRegisters

<div>

    // AArch64_ResetGeneralRegisters()
    // ===============================
    func AArch64_ResetGeneralRegisters()
    begin
        for i = 0 to 30 do
            X{64}(i) = ARBITRARY : bits(64);
        end;
    end;

</div>

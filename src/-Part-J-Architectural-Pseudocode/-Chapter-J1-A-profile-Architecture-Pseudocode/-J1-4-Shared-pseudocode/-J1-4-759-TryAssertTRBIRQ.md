##### ​J1.4.759 TryAssertTRBIRQ

##### J1.4.759 TryAssertTRBIRQ

<div>

    // TryAssertTRBIRQ()
    // =================
    // Assert TRBIRQ pin when appropriate.
    func TryAssertTRBIRQ()
    begin
        if TRBEInterruptEnabled() && TRBSR_EL1().IRQ == ‘1’ then
            SetInterruptRequestLevel(InterruptID_TRBIRQ, HIGH);
        else
            SetInterruptRequestLevel(InterruptID_TRBIRQ, LOW);
        end;
        return;
    end;

</div>

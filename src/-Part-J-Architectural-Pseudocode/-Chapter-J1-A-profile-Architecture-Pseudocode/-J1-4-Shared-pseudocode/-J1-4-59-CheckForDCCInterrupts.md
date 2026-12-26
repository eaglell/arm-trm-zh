##### ​J1.4.59 CheckForDCCInterrupts

##### J1.4.59 CheckForDCCInterrupts

<div>

    // CheckForDCCInterrupts()
    // =======================
    func CheckForDCCInterrupts()
    begin
        let commrx : boolean = (EDSCR().RXfull == ‘1’);
        let commtx : boolean = (EDSCR().TXfull == ‘0’);
        // COMMRX and COMMTX support is optional and not recommended for new designs.
        // SetInterruptRequestLevel(InterruptID_COMMRX, if commrx then HIGH else LOW);
        // SetInterruptRequestLevel(InterruptID_COMMTX, if commtx then HIGH else LOW);
        // The value to be driven onto the common COMMIRQ signal.
        var commirq : boolean;
        if ELUsingAArch32(EL1) then
            commirq = ((commrx && DBGDCCINT().RX == ‘1’) ||
                       (commtx && DBGDCCINT().TX == ‘1’));
        else
            commirq = ((commrx && MDCCINT_EL1().RX == ‘1’) ||
                       (commtx && MDCCINT_EL1().TX == ‘1’));
        end;
        SetInterruptRequestLevel(InterruptID_COMMIRQ, if commirq then HIGH else LOW);
        return;
    end;

</div>

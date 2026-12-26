##### ​J1.2.11 BRBEMispredictAllowed

##### J1.2.11 BRBEMispredictAllowed

<div>

    // BRBEMispredictAllowed()
    // =======================
    // Returns TRUE if the recording of branch misprediction is allowed,
    // FALSE otherwise.
    func BRBEMispredictAllowed() => boolean
    begin
        if HaveEL(EL2) && BRBCR_EL2().MPRED == ‘0’ then return FALSE; end;
        if BRBCR_EL1().MPRED == ‘0’ then return FALSE; end;
        return TRUE;
    end;

</div>

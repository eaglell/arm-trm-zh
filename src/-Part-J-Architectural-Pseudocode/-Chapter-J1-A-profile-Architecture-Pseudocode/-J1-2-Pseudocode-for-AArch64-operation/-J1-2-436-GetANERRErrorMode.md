##### ​J1.2.436 GetANERRErrorMode

##### J1.2.436 GetANERRErrorMode

<div>

    // GetANERRErrorMode()
    // ===================
    // Returns the ANERR implementation level
    impdef func GetANERRErrorMode() => ErrSignalMode
    begin
        return ErrSignalMode_EnxNERRIndependent;
    end;

</div>

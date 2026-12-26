##### ​J1.2.435 GetADERRErrorMode

##### J1.2.435 GetADERRErrorMode

<div>

    // GetADERRErrorMode()
    // ===================
    // Returns the ADERR implementation level
    impdef func GetADERRErrorMode() => ErrSignalMode
    begin
        return ErrSignalMode_EnxNERRIndependent;
    end;

</div>

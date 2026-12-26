##### ​J1.2.333 CPYParams

##### J1.2.333 CPYParams

<div>

    // CPYParams
    // =========
    type CPYParams of record {
        stage : MOPSStage,
        implements_option_a : boolean,
        forward : boolean,
        cpysize : integer,
        stagecpysize : integer,
        toaddress : bits(64),
        fromaddress : bits(64),
        nzcv : bits(4),
        n : integer,
        d : integer,
        s : integer
    };

</div>

##### ​J1.2.364 SETParams

##### J1.2.364 SETParams

<div>

    // SETParams
    // =========
    type SETParams of record {
        stage : MOPSStage,
        implements_option_a : boolean,
        is_setg : boolean,
        setsize : integer,
        stagesetsize : integer,
        toaddress : bits(64),
        nzcv : bits(4),
        n : integer,
        d : integer,
        s : integer
    };

</div>

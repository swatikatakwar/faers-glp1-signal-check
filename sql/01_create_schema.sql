CREATE DATABASE faers_glp1;
GO
USE faers_glp1;
GO
CREATE TABLE dbo.report_groups (
    primaryid      VARCHAR(20)  NOT NULL PRIMARY KEY,
    exposure_group VARCHAR(12)  NOT NULL,
    ingredients    VARCHAR(100) NULL
);
CREATE TABLE dbo.report_event_pairs (
    primaryid      VARCHAR(20)  NOT NULL,
    pt             NVARCHAR(200) NOT NULL,
    exposure_group VARCHAR(12)  NOT NULL,
    CONSTRAINT PK_pairs PRIMARY KEY (primaryid, pt)
);

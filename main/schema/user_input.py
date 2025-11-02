from pydantic import BaseModel,Field
from typing import Literal,Annotated




class user_input(BaseModel):
    Date:Annotated[str,Field(..., description="Enter the date")]
    Store:Annotated[int,Field(...,description="Enter the type of Store",gt=0,lt=1116)]
    Open:Annotated[Literal[0,1],Field(...,description="Enter whther the store is open or not")]
    Promo:Annotated[Literal[0,1],Field(...,description="Enter the promo")]
    StoreType:Annotated[Literal["a","b","c","d"],Field(..., description="Enter the storetype")]
    StateHoliday:Annotated[Literal["0","a","b","c"],Field(..., description="Enter the Stateholiday")]
    SchoolHoliday:Annotated[Literal[0,1],Field(..., description="Enter the School holiday")]
    Assortment:Annotated[Literal["a","b","c"],Field(...,description="Enter the Assortment")]
    CompetitionDistance:Annotated[int, Field(...,description="Enter the Competetion Distance",gt=2000,lt=7586)]
    CompetitionOpenSinceMonth:Annotated[int, Field(...,description="Enter the month",gt=0,lt=100)]
    CompetitionOpenSinceYear:Annotated[int,Field(..., description="Enter the Competetion open since year")]
    Promo2:Annotated[Literal[0,1],Field(...,description="Enter the Promo2")]
    Promo2SinceWeek:Annotated[int,Field(...,description="Enter the promo2 since week")]
    Promo2SinceYear:Annotated[int, Field(..., description="Enter the Promo2since year")]
    isPromoMonth:Annotated[Literal[0,1],Field(..., description="Enter the isPromoMonth")]
    


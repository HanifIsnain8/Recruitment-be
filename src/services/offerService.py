from src.config.database import db
from src.schemas.offerSchema import OfferCreate
from datetime import datetime, time
from src.utils.date import to_datetime

class offerService:
    async def createOffer(offer: OfferCreate):
        start_dt = to_datetime(offer.startDate)
        deadline_dt = to_datetime(offer.confirmDeadline)

        new_offer = await db.offer.create(
            data={
                "applicationId": offer.applicationId,
                "salaryAmount": offer.salaryAmount,
                "startDate": start_dt,
                "confirmDeadline": deadline_dt,
            }
        )

        return new_offer
    
    async def getOfferbyId(offerId: str):
        offer = await db.offer.find_unique(where={"offerId": offerId})
        return offer

    async def getOfferbyuserId(userId: str):
        offerList = await db.offer.find_many(
            where={
                "application": {
                    "userId": userId
                }
            }
        )
        if not offerList:
            return None
        return offerList
    
    async def rejectOffer(offerId: str,):
        updatedOffer = await db.offer.update(
            where={ "offerId": offerId },
            data={ "status": "REJECTED",}
        )
        return updatedOffer
    
    async def acceptOffer(offerId: str,):
        updatedOffer = await db.offer.update(
            where={ "offerId": offerId },
            data={ "status": "ACCEPTED",}
        )
        return updatedOffer
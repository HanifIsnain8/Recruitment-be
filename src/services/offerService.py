from src.config.database import db
from src.schemas.offerSchema import OfferCreate
from datetime import datetime, time
from src.utils.date import toDatetime

class offerService:
    async def createOffer(offer: OfferCreate):
        start_dt = toDatetime(offer.startDate)
        deadline_dt = toDatetime(offer.confirmDeadline)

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
    
    async def getOfferbyApplicationId(applicationId: str):
        offer = await db.offer.find_first(
            where={
                "applicationId": applicationId
            }
        )
        return offer
    
    async def getOfferbyJobId(jobId: str):
        offerList = await db.offer.find_many(
            where={
                "application": {
                    "jobId": jobId
                }
            },
            include={
                "application": {
                    "include": {
                        "user": {
                            "include": {
                                "profile": True
                            }
                        },
                        "job": {
                            "include": {
                                "department": True,
                                "position": True
                            }
                        }
                    }
                }
            }
        )

        return offerList

    async def getOfferbyuserId(userId: str):
        offerList = await db.offer.find_many(
            where={
                "application": {
                    "userId": userId
                }
            },
            include={
                "application": {
                    "include": {
                        "user": {
                            "include": {
                                "profile": True
                            }
                        },
                        "job": {
                            "include": {
                                "department": True,
                                "position": True
                            }
                        }
                    }
                }
            }
        )
        if not offerList:
            return None
        return offerList
    
    async def rejectOffer(offerId: str,):
        updatedOffer = await db.offer.update(
            where={ "offerId": offerId },
            data={ "status": "REJECTED",
                   "responseDate": datetime.now() }
        )
        return updatedOffer
    
    async def acceptOffer(offerId: str,):
        updatedOffer = await db.offer.update(
            where={ "offerId": offerId },
            data={ "status": "ACCEPTED",
                   "responseDate": datetime.now() }
        )
        return updatedOffer
    
    async def markExpired(offerId: str):
        return await db.offer.update(
            where={"offerId": offerId},
            data={"status": "EXPIRED"}
        )
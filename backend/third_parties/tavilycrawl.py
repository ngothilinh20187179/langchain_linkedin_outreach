
import asyncio
from langchain_tavily import TavilyCrawl
from langchain_core.documents import Document

async def craw_linkedin_data(linkedin_url: str):
    """Crawl the information from the LinkedIn profile"""
    crawler = TavilyCrawl(
        max_depth=2,
        limit=10,
    )
    crawl_results = await crawler.ainvoke({"url": linkedin_url})
    all_docs = []
    for crawl_result_item in crawl_results["results"]:
        all_docs.append(
            Document(
                page_content=crawl_result_item["raw_content"],
                metadata={"source": crawl_result_item["url"]},
            )
        )
    return all_docs

async def main():
    crawled_data = await craw_linkedin_data(linkedin_url="https://www.linkedin.com/in/tuyen-nguyen-905883201/")
    print(crawled_data)

if __name__ == "__main__":
    asyncio.run(main())